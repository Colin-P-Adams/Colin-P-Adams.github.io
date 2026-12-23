"""Writes the Active vs Passive Investing graphs.
Run: python3 make.py && sh ../../build.sh ../../../images/money-and-banking/active-vs-passive-investing"""
import math
# Total risk falls with more stocks; systematic risk stays
pts=" -- ".join(f"({x},{150+300*math.exp(-(x-40)/70):.1f})" for x in range(40,481,10))
open("ch-diversification.tikz","w").write(rf"""\begin{{tikzpicture}}[scale=0.01]
\node[font=\bfseries] at (250,545) {{Diversification}};
\draw[thick,->] (0,0) -- (0,500) node[above] {{Risk}};
\draw[thick,->] (0,0) -- (500,0) node[right] {{Number of Stocks}};
\draw[thick] {pts};
\node[anchor=west] at (485,152) {{Total Risk}};
\draw[dashed, thick] (0,150) -- (480,150);
\draw[<->, thick] (100,154) -- (100,{150+300*math.exp(-60/70)-4:.0f});
\draw[thin] (100,{150+150*math.exp(-60/70):.0f}) -- (175,330);
\node[anchor=west, align=left] at (178,335) {{Idiosyncratic\\Risk}};
\draw[<->, thick] (300,4) -- (300,146);
\node[anchor=west, align=left] at (308,75) {{Systematic\\Risk}};
\end{{tikzpicture}}
""")
# Fund manager's choice
open("ch-fund-manager.tikz","w").write(r"""\begin{tikzpicture}[scale=0.02, every node/.style={align=center}]
\node[draw, thick, rounded corners, inner sep=6pt] (m) at (0,125) {Fund\\Manager};
\node[draw, thick, rounded corners, inner sep=6pt] (t) at (150,210) {Track the market\\10\%: money flows out};
\node[draw, thick, rounded corners, inner sep=6pt] (g) at (150,65) {Gamble};
\node[draw, thick, rounded corners, inner sep=6pt] (h) at (310,115) {16\%: money\\pours in};
\node[draw, thick, rounded corners, inner sep=6pt] (l) at (310,15) {2\%: money flows\\out even faster};
\draw[thick,->] (m) -- (t);
\draw[thick,->] (m) -- (g);
\draw[thick,->] (g) -- node[above left] {50\%} (h);
\draw[thick,->] (g) -- node[below left] {50\%} (l);
\end{tikzpicture}
""")
