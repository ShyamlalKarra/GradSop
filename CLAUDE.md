# GradSop: linked statements

`uw-seattle/Karra_SOP_UW.tex` and `ut-austin/Karra_SOP_UT.tex` share one structure
(opening -> why this advisor -> Research Background -> Research Directions -> closing).

Rule: whenever one SoP is edited, open the other and check whether the same change
(or its advisor-specific analogue) belongs there too. Report the answer to Shyam.

Markers:
- In the UW file, `\ut{...}` (purple) = text to carry over to UT.
- In the UT file, `\uw{...}` (purple) = text to carry over to UW.
- `\added{...}` (purple, UT) = newly added text for Shyam to review.
- `\old{...}` (red, struck) / `\new{...}` (teal) = pending edits for Shyam to accept.

Advisor paragraph (paragraph 2): UW = Tatlock (egg, Ruler); UT = Dillig (SyPet, Revamp).
Both must stay at 2 pages; build with `pdflatex <file>.tex` inside the school folder.

"I" vs "we" (Shyam's rule, both SoPs): joint work (VMCAI 2024, FSTTCS 2025, RSSRail 2019,
Petri Nets 2020) is "we" / "my coauthors and I"; "I" only for work Shyam did alone
(e.g. the EXPSPACE-hardness proof). Check every claim sentence against this.

After every edit: rebuild, push, and send the PDF to Shyam rendered (display=render) so the
latest version opens in the side panel.

Final clean PDFs (no review colors; own papers blue, other links black but clickable):
run `python3 make_final.py` after any edit. It writes `<school>/<name>_final.tex/.pdf`
from the working (marked-up) files. Never edit the `_final.tex` files by hand.
