"""Run every independent calculation and atomically replace the sorted transcript."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4, help="number of independent programs to run concurrently")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")

    directory = Path(__file__).resolve().parent
    programs = sorted(directory.glob("check_*.py"))
    environment = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    transcript = directory / "verification.txt"
    with tempfile.TemporaryDirectory(prefix="verification-", dir=directory.parent / "work") as temporary_name:
        temporary = Path(temporary_name)

        def run(program):
            log = temporary / (program.stem + ".txt")
            with log.open("w", encoding="utf-8") as output:
                result = subprocess.run(
                    [sys.executable, "-u", str(program)], cwd=directory.parent,
                    env=environment, stdout=output, stderr=subprocess.STDOUT
                )
            if result.returncode:
                tail = "\n".join(log.read_text(encoding="utf-8").splitlines()[-12:])
                raise RuntimeError(f"{program.name} exited {result.returncode}\n{tail}")
            return log

        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            merged = temporary / "verification.txt"
            with merged.open("w", encoding="utf-8") as out:
                for count, (program, log) in enumerate(zip(programs, executor.map(run, programs), strict=True), 1):
                    out.write(program.name + "\n")
                    out.write(log.read_text(encoding="utf-8"))
                    out.write("\n")
                    if count % 25 == 0:
                        print(f"{count} of {len(programs)} programs verified.", flush=True)
        merged.replace(transcript)
    print(f"All {len(programs)} programs passed. Output is in {transcript}.")


if __name__ == "__main__":
    main()
