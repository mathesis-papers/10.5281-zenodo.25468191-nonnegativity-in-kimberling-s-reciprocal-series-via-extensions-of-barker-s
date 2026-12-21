Nonnegativity in Kimberling's reciprocal series
Haobo Ma and Wenlin Zhang, CC BY 4.0

Build note.tex with Tectonic 0.17.0 using tectonic note.tex, or run
pdflatex note.tex twice. The bibliography is embedded.

Run python3 verify.py for the finite arithmetic checks. To reproduce
verification.json, save the three OEIS tables at the source_url links
in verification.json under tables/ using their original filenames.
Run python3 verify.py --tables-dir tables. The --download-tables option
can fetch the files when OEIS accepts automated requests.

Theorem 1 and Corollaries 2 through 5 give the written arguments.
Section 4 describes the exact scope of the linked Lean declarations.
The Python checks cover the stated finite ranges and the cutoff by
residue classes. SHA256SUMS gives the digests of the five files.
