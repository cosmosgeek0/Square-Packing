# Square Packing

**A certified refinement of a 43-square rectangular packing.** The supplied decimal coordinates place 43 unit squares in a rectangle measuring 4.997431 by 9.997431. This is a refinement of the configuration in Figure 4 of Arslanov, Mustafin and Shangitbayev (2021). Rational interval bounds certify all 903 pairwise separations and every wall clearance. The paper also proves a restricted corner-grid counting formula. It makes no claim of a new square-container record or a prize-winning entry.

[Manuscript](square_packing.pdf) · [Editable LaTeX](square_packing.tex) · [43-square coordinates](rectangle43.csv) · [Coordinate provenance](rectangle43_provenance.json)

To reproduce the rectangle certificate, run `python3 verify_rectangle43.py --self-test` in this directory with Python 3.10 or later. The [verifier](verify_rectangle43.py) uses only the standard library. The separate [combinatorics checker](verify_combinatorics.py) uses the [finite graphs](finite_graphs.json) and verifies claims about those explicit graphs.

## Earlier layouts and finite graph inputs

The [packing data supplement](Square-Packing-delta.zip) reconstructs 3,864 historical placement rows across 15 puzzles from project refinements of the 26-, 38-, 58- and 64-square layouts. All 15 have since been improved. It also supplies the exact site lists behind 13 finite graphs. Nine have certified maximum 35 on those lists. See the guide for scope, upstream attribution, replay commands, and which historical comparisons remain unverified.

## Historical packing constructions

[Coordinates, construction code and provenance](packing-construction-replay.zip). The standalone replay reconstructs a 381-square configuration and supplies both versions of a 598-square layout. For the latter the side falls from 24.9300312531 to 24.9289956931. The archive also includes two 64-square rectangular refinements and ten exact 36-square trade-offs with their design credits. Run `python3 packing_replay.py` after extraction. The examples run offline and do not require the former master submission. Numerical comparisons refer to the stated historical layouts.
