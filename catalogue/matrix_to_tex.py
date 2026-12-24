"""Write the full Tamil Tooling Matrix as a LaTeX longtable (Appendix A)."""
import csv, sys
src = sys.argv[1] if len(sys.argv) > 1 else "tamil_tooling_matrix.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "matrix_table.tex"
def esc(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("~", r"\textasciitilde{}"), ("—", "--")]:
        t = t.replace(a, b)
    return t
rows = list(csv.DictReader(open(src, encoding="utf-8")))
L = []
L.append(r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.3cm}>{\raggedright\arraybackslash}p{1.1cm}>{\raggedright\arraybackslash}p{6.5cm}>{\raggedright\arraybackslash}p{1.6cm}@{}}")
L.append(r"\caption{The Tamil Tooling Matrix, version 0.1 (documentation tier). Ratings: W works, P partial, A adaptable, M missing. Planned check: the evidence tier each tool is scheduled for.}\label{tab:matrix}\\")
L.append(r"\toprule Tool & Rating & Evidence and main Tamil difficulty & Planned check \\ \midrule \endfirsthead")
L.append(r"\toprule Tool & Rating & Evidence and main Tamil difficulty & Planned check \\ \midrule \endhead")
L.append(r"\bottomrule \endfoot")
cur = None
code = {"works": "W", "partial": "P", "adaptable": "A", "missing": "M"}
for r in rows:
    if r["layer"] != cur:
        cur = r["layer"]
        L.append(r"\multicolumn{4}{@{}l}{\emph{" + esc(cur) + r"}} \\*")
    diff = r["breaks_on"]
    ev = esc(r["evidence"]) + ("" if diff in ("—", "") else "; \\textit{" + esc(diff) + "}")
    L.append(f"{esc(r['tool'])} & {code[r['rating']]} & {ev} & {esc(r['planned_check'])} \\\\")
L.append(r"\end{longtable}")
open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("wrote", out, len(rows))
