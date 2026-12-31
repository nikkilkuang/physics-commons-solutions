p='reviews/review_C_final_text.md'; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
rep("## Check of the repaired files (16:30 UTC)","## Check of the repaired files (state of 16:31 UTC)")
rep("| `status.json` | `be624b80faddfa8e` |","| `status.json` | `16f91a2198ae808d` |")
rep("| 6 | repaired: `solution/code/` is now identical to `num/` (`diff -rq`) |",
    "| 6 | repaired at 16:30 (`diff -rq` empty). At 16:31 a new script, `arxiv_search4.py`, was added to `num/`, so the copy must be refreshed once more at the end. |")
rep("**One wording left, optional.** README line 89 says","**One wording left, optional.** README line 89 (new numbering) says")
rep("The verdict in (i) and the opinion in (v) also hold for the repaired files.\n",
    "`status.json` now calls the result new \"as far as these searches show\". That is a suitable wording; I did not check novelty myself.\n\nThe verdict in (i) and the opinion in (v) also hold for the repaired files. Changes made after 16:31 are not covered by this report.\n")
open(p,'w').write(s); print("ok",len(s))
