#!/bin/sh
# Compile every .tikz file in this folder to an SVG with the same name.
# Usage: sh build.sh OUTPUT_DIR
set -e
OUT="$1"; mkdir -p "$OUT"
for f in *.tikz; do
  n="${f%.tikz}"
  cat > _tmp.tex <<EOF
\documentclass[tikz,border=6pt]{standalone}
\usepackage{amsmath,amssymb}
\usetikzlibrary{positioning,trees}
\begin{document}
\input{$f}
\end{document}
EOF
  pdflatex -interaction=nonstopmode -halt-on-error _tmp.tex > /dev/null
  pdftocairo -svg _tmp.pdf "$OUT/$n.svg"
  # Round coordinates to 2 decimals to shrink the file (no visible change)
  python3 -c "import re,sys; p=sys.argv[1]; s=open(p).read(); open(p,'w').write(re.sub(r'(\d+\.\d{2})\d+', r'\1', s))" "$OUT/$n.svg"
done
rm -f _tmp.*
