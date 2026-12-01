# Square Packing

**A certified refinement of a 43-square rectangular packing.** The supplied decimal coordinates place 43 unit squares in a rectangle measuring 4.997431 by 9.997431. This is a refinement of the configuration in Figure 4 of Arslanov, Mustafin and Shangitbayev (2021). Rational interval bounds certify all 903 pairwise separations and every wall clearance. The paper also proves a restricted corner-grid counting formula. It makes no claim of a new square-container record or a prize-winning entry.

[Manuscript](square_packing.pdf) · [Editable LaTeX](square_packing.tex) · [43-square coordinates](rectangle43.csv) · [Coordinate provenance](rectangle43_provenance.json)

To reproduce the rectangle certificate, run `python3 verify_rectangle43.py --self-test` in this directory with Python 3.10 or later. The [verifier](verify_rectangle43.py) uses only the standard library. The separate [combinatorics checker](verify_combinatorics.py) uses the [finite graphs](finite_graphs.json) and verifies claims about those explicit graphs.
