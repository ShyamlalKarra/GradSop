#!/usr/bin/env python3
"""Make clean final SOPs: all markup colors black, own papers blue (venue labels,
citation numbers, bibliography entries), other citations/links black but clickable.
Usage: python3 make_final.py  (writes <school>/<name>_final.tex and builds the PDF)"""
import re, subprocess, os
OWN = {"games", "dtn", "invariants", "rail"}
FILES = [("uw-seattle", "Karra_SOP_UW"), ("ut-austin", "Karra_SOP_UT"), ("portland-state", "Karra_SOP_PSU")]
CLEAN = r"""
% ---- final clean version: no review colors ----
\renewcommand{\new}[1]{#1}
\providecommand{\ut}[1]{#1}\renewcommand{\ut}[1]{#1}
\providecommand{\uw}[1]{#1}\renewcommand{\uw}[1]{#1}
\providecommand{\added}[1]{#1}\renewcommand{\added}[1]{#1}
\definecolor{parameterbrown}{HTML}{000000}
"""
for d, name in FILES:
    s = open(f"{d}/{name}.tex").read()
    s = s.replace("citecolor=optionalblue", "citecolor=black")
    s = s.replace(r"\begin{document}", CLEAN + r"\begin{document}", 1)
    def cite(m):
        keys = {k.strip() for k in m.group(1).split(",")}
        if keys <= OWN:
            return r"{\hypersetup{citecolor=optionalblue}\cite{" + m.group(1) + "}}"
        assert not (keys & OWN), m.group(0)
        return m.group(0)
    s = re.sub(r"\\cite\{([^}]*)\}", cite, s)
    for k in OWN:
        s = s.replace(r"\bibitem{%s} \textbf{" % k,
                      r"\bibitem{%s} \hypersetup{urlcolor=optionalblue}\color{optionalblue}\textbf{" % k)
    # every non-own entry starts black again
    def bib(m):
        return m.group(0) if m.group(1) in OWN else r"\hypersetup{urlcolor=black}\color{black}" + m.group(0)
    s = re.sub(r"\\bibitem\{([^}]*)\}", bib, s)
    out = f"{name}_final"
    open(f"{d}/{out}.tex", "w").write(s)
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", out + ".tex"], cwd=d,
                       stdout=subprocess.DEVNULL)
    print(d, out)
