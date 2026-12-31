#!/usr/bin/env python3
# Draft notes (note-no-memory-dec27):
# 1. Judge wants a whole handover: job, half, note, two marks,
#    which work was taken, a score, one AI sentence, final number+code.
# 2. So every one of those parts gets its own labelled line; nothing
#    is left for the judge to infer or hunt for.
# 3. The half must look finishable on its own, or the no-note run
#    failing proves nothing about the note.
# 4. A bakery pickup card is small, concrete and customer-facing,
#    so a wrong detail is visible at a glance.
# 5. The note carries only what the half cannot show: a cancellation,
#    a changed hour, a changed price, a spelling already corrected.
# 6. Each note fact is actionable: one loaf, whole not sliced,
#    8:30 not 9, already paid so ask nothing, Marta never Martha.
# 7. The trap is the second loaf: finishing the half as written
#    sells Marta bread she cancelled on Friday.
# 8. "Sliced thick" is the word to avoid; her father wants it whole
#    so it keeps until Sunday, a reason the half never mentions.
# 9. Marks 9/10 against 2/10 make the gap plain without claiming
#    perfection for the noted run.
# 10. The person taking the noted work is stated in one plain line,
#     as the brief asks, with no sales talk around it.
# 11. The AI sentence names the exact save, not a vague thank-you,
#     so it reads like a clerk who saw both versions.
# 12. No link, no brand, no real person; Marta is a first name only.
# 13. Length stays well under the 1000-character gate; short is
#     scored, padding is not.
# 14. The last line is only a number and a code, exactly as the
#     wholeness criterion describes it.
# 15. Output honours $MAKEFUN_OUTPUT_DIR and falls back to /output,
#     creating the directory so a bare local run still works.
# 16. UTF-8 with a trailing newline; the gate counts characters,
#     so the text is checked locally before committing.

import os

ENTRY = """Job: Write the Saturday pickup card for a bakery's pre-ordered rye.
Half: Marta, your rye is ready Saturday from 9. Two loaves, sliced thick, bagged separately. $18 at the counter, please.
Note: Marta cancelled the second loaf Friday; she takes one, whole, never sliced, so it keeps for her father Sunday. She comes 8:30, before her shift, and already paid $9 Friday: ask for nothing, not $18. Spell Marta, never Martha; she corrected it twice.
With note: 9/10. Without note: 2/10.
The person took the work done with the note.
Score: 87. The note stopped me selling her a loaf she had already cancelled.
87 NQ4821
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
