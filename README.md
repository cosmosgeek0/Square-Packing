# Square Packing

**Interlocking rectangular donors and transported seams.** The paper gives the 381- and 598-square constructions, the roles of the rectangular donors, and the side-length changes. It distinguishes the 35 public historical comparisons from the separate frozen-catalogue comparisons. [Read the PDF](interlocking-donors-and-transported-seams-corrected.pdf) · [LaTeX](interlocking-donors-and-transported-seams-corrected.tex).

**A certified refinement of a 43-square rectangular packing.** The supplied decimal coordinates place 43 unit squares in a rectangle measuring 4.997431 by 9.997431. This is a refinement of the configuration in Figure 4 of Arslanov, Mustafin and Shangitbayev (2021). Rational interval bounds certify all 903 pairwise separations and every wall clearance. The paper also proves a restricted corner-grid counting formula. It makes no claim of a new square-container record or a prize-winning entry.

[Manuscript](square_packing.pdf) · [Editable LaTeX](square_packing.tex) · [43-square coordinates](rectangle43.csv) · [Coordinate provenance](rectangle43_provenance.json)

To reproduce the rectangle certificate, run `python3 verify_rectangle43.py --self-test` in this directory with Python 3.10 or later. The [verifier](verify_rectangle43.py) uses only the standard library. The separate [combinatorics checker](verify_combinatorics.py) uses the [finite graphs](finite_graphs.json) and verifies claims about those explicit graphs.

## Earlier layouts and finite graph inputs

The [packing data supplement](Square-Packing-delta.zip) reconstructs 3,864 historical placement rows across 15 puzzles from project refinements of the 26-, 38-, 58- and 64-square layouts. All 15 have since been improved. It also supplies the exact site lists behind 13 finite graphs. Nine have certified maximum 35 on those lists. See the guide for scope, upstream attribution, replay commands, and which historical comparisons remain unverified.

## Historical packing constructions

[Coordinates, construction code and provenance](packing-construction-replay.zip). The standalone replay reconstructs a 381-square configuration and supplies both versions of a 598-square layout. For the latter the side falls from 24.9300312531 to 24.9289956931. The archive also includes two 64-square rectangular refinements and ten exact 36-square trade-offs with their design credits. Run `python3 packing_replay.py` after extraction. The examples run offline and do not require the former master submission. Numerical comparisons refer to the stated historical layouts.

[Historical side-length comparisons for 35 sizes](historical-side-comparisons.csv). The baseline is the actual stage-523 submission. For the 34 refinements through stage 530 the weighted decrease totals 0.001921656432, weighting each side-length difference by 1/√n. The additional 549-square configuration matches the side recorded in the stage-531 log. The 552-square entry from that log is excluded because its matching coordinates were not recovered. The CSV can be used directly for side-length comparisons.

Both layouts in each row were checked from their coordinates. The bounding side is the larger of the two axis-aligned spans, using half-width (|cos θ| + |sin θ|)/2 for each square. A floating-point separating-axis test used tolerance 10⁻¹⁰. Values are rounded to twelve decimals. These are historical numerical comparisons, without an optimality or official-score claim.
