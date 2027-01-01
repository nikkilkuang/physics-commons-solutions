"""The single computable candidate oracle in effective-oracle.md.

The reference evaluator enumerates complete truth tables and is intended for
short addresses. Its exponential-space bound does not give a practical clock.
"""
import argparse
from dataclasses import dataclass
from itertools import permutations


IDENTITY = tuple(range(5))
BYTE_PERMUTATIONS = tuple(permutations(IDENTITY)) + (IDENTITY,) * 136


def decode_program(index):
    """Length-lexicographic binary strings, with unary integer fields."""
    code = format(index + 1, "b")[1:]
    if not code.endswith("1"):
        return 1, ()
    fields = [len(field) for field in code[:-1].split("1")]
    if (len(fields) - 1) % 5:
        return 1, ()
    instructions = tuple(tuple(fields[i:i + 5]) for i in range(1, len(fields), 5))
    return fields[0] + 1, instructions


def run_program(instructions, n, witness, coins, clock, lookup, query_limit=None):
    registers = {0: "1" * n, 1: witness, 2: coins}
    pc = 0
    for _ in range(clock):
        if pc >= len(instructions):
            return False
        opcode, a, b, c, d = instructions[pc]
        pc += 1
        if opcode == 0:
            return False
        if opcode == 1:
            return True
        value = registers.get(a, "")
        if opcode == 2:
            registers[a] = ""
        elif opcode in (3, 4):
            registers[a] = str(opcode - 3) + value
        elif opcode == 5:
            if value:
                pc = c if value[0] == "0" else d
                registers[a] = value[1:]
            else:
                pc = b
        elif opcode == 6:
            registers[b] = value
        elif opcode == 7:
            if query_limit is not None:
                if query_limit == 0:
                    return False
                query_limit -= 1
            registers[b] = str(lookup(value))
        elif opcode == 8:
            pc = a
        else:
            return False
    return False


def majority_row(instructions, n, clock, lookup, query_limit=None):
    if not instructions or instructions[0][0] == 0:
        return False
    if instructions[0][0] == 1:
        return True
    count = 1 << clock
    binary = f"0{clock}b"
    for row in range(count):
        witness = format(row, binary)
        ones = 0
        for column in range(count):
            ones += run_program(instructions, n, witness, format(column, binary), clock, lookup, query_limit)
            if 2 * ones > count:
                return True
            if 2 * (ones + count - column - 1) <= count:
                break
    return False


def word_accepts(n, encoded):
    """Apply the lexicographically ranked permutation bytes in written order."""
    if n < 3 or encoded < 0 or encoded.bit_length() > 1 << n:
        raise ValueError("The encoded table must fit a whole-byte block.")
    action = IDENTITY
    # Leading zero bytes encode identity permutations.
    significant_bytes = (encoded.bit_length() + 7) // 8
    for shift in range(8 * (significant_bytes - 1), -1, -8):
        factor = BYTE_PERMUTATIONS[(encoded >> shift) & 255]
        action = tuple(factor[value] for value in action)
    return action == IDENTITY


def table_bit(address, encoded):
    if not encoded:
        return 0
    shift = (1 << len(address)) - 1 - int(address, 2)
    if shift >= encoded.bit_length():
        return 0
    return (encoded >> shift) & 1


def first_failure(n, instructions, clock, blocks):
    width = 1 << n
    encoded = 0
    while encoded.bit_length() <= width:
        def lookup(address):
            table = encoded if len(address) == n else blocks.get(len(address), 0)
            return table_bit(address, table)

        if majority_row(instructions, n, clock, lookup) != word_accepts(n, encoded):
            return encoded
        encoded += 1
    return None


def committed_blocks(limit, decode=decode_program, find_failure=first_failure):
    """Compute all nonzero tables at lengths at most limit."""
    blocks = {}
    n = 3
    candidate = 0
    while n <= limit:
        exponent, instructions = decode(candidate)
        clock = (n + 2) ** exponent
        if clock <= 1 << n:
            bad = find_failure(n, instructions, clock, blocks)
            if bad is not None:
                if bad:
                    blocks[n] = bad
                candidate += 1
                n = max(n, 2 * clock) + 1
                continue
        n += 1
    return blocks


def oracle_bit(address):
    if any(bit not in "01" for bit in address):
        raise ValueError("An address must be a binary string.")
    blocks = committed_blocks(len(address))
    return table_bit(address, blocks.get(len(address), 0))


LAST_COLUMN = object()


@dataclass(frozen=True)
class QueryBlock:
    tag: str
    rows: int
    row_width: int
    column_width: int

    @property
    def address_length(self):
        return len(self.tag) + self.row_width + self.column_width

    def bit(self, address, table):
        if len(address) != self.address_length or not address.startswith(self.tag) or table == 0:
            return 0
        split = len(self.tag) + self.row_width
        row = int(address[len(self.tag):split], 2)
        if row >= self.rows:
            return 0
        column_string = address[split:]
        if table is LAST_COLUMN:
            return int("0" not in column_string)
        columns = 1 << self.column_width
        shift = (self.rows - row) * columns - 1 - int(column_string, 2)
        return 0 if shift >= table.bit_length() else (table >> shift) & 1

    def answer(self, table):
        columns = 1 << self.column_width
        if table.bit_length() <= (self.rows - 1) * columns:
            return False
        overlap = (1 << columns) - 1
        for row in range(self.rows):
            overlap &= table >> (row * columns)
        return bool(overlap.bit_count() % 2)


def first_cap_failure(n, instructions, clock, cap, layout, blocks):
    # In the first nonzero GIP table each row has only its last bit set.
    if not instructions or instructions[0][0] == 0:
        return LAST_COLUMN
    if instructions[0][0] == 1:
        return 0
    entries = layout.rows * (1 << layout.column_width)
    encoded = 0
    while encoded.bit_length() <= entries:
        def lookup(address):
            if len(address) == layout.address_length:
                return layout.bit(address, encoded)
            if len(address) in blocks:
                earlier, table = blocks[len(address)]
                return earlier.bit(address, table)
            return 0

        if majority_row(instructions, n, clock, lookup, query_limit=2*cap) != layout.answer(encoded):
            return encoded
        encoded += 1
    return None


def cap_oracle_bit(address):
    """The separate all-query-budgets oracle from Theorem 2."""
    if any(bit not in "01" for bit in address):
        raise ValueError("An address must be a binary string.")
    n = 1
    round_number = 1
    blocks = {}
    while True:
        for d in range(1, round_number + 1):
            for index in range(round_number - d + 1):
                exponent, instructions = decode_program(index)
                while n <= len(address):
                    cap = (n + 2) ** d
                    rows = 2*cap + 2
                    layout = QueryBlock("1"*d + "0" + "1"*n + "0", rows,
                                        (rows-1).bit_length(), 3*rows+n)
                    if layout.address_length > len(address):
                        return 0
                    clock = (n + 2) ** exponent
                    if clock <= 1 << layout.address_length:
                        bad = first_cap_failure(n, instructions, clock, cap, layout, blocks)
                        if bad is not None:
                            if layout.address_length == len(address):
                                return layout.bit(address, bad)
                            if bad != 0:
                                blocks[layout.address_length] = (layout, bad)
                            n = max(layout.address_length, 2*clock) + 1
                            break
                    n += 1
                else:
                    return 0
        round_number += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("address", help="a short binary address, in left-to-right bit order")
    parser.add_argument("--query-budgets", action="store_true", help="evaluate the proved restricted separation")
    args = parser.parse_args()
    print(cap_oracle_bit(args.address) if args.query_budgets else oracle_bit(args.address))
