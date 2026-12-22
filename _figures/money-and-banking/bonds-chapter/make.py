"""Writes the Bonds chapter graphs. Run: python3 make.py && sh ../../build.sh ../../../images/money-and-banking/bonds"""
def panel(ox, title, ylab, curves, pts, ylabels, xlabels):
    L=[rf"\begin{{scope}}[xshift={ox}cm, scale=0.01]",
       rf"\node[font=\bfseries] at (330,545) {{{title}}};",
       rf"\draw[thick,->] (0,0) -- (0,500) node[above] {{{ylab}}};",
       r"\draw[thick,->] (0,0) -- (500,0) node[right] {Quantity};"]
    for a,b,lab,pos in curves:
        L.append(rf"\draw[thick] {a} -- {b};")
        L.append(rf"\node[font=\bfseries, anchor=west] at {pos} {{{lab}}};")
    for x,y in pts:
        L += [rf"\filldraw[black] ({x},{y}) circle (6pt);", rf"\draw[dashed, thick] ({x},{y}) -- ({x},0);", rf"\draw[dashed, thick] ({x},{y}) -- (0,{y});"]
    for y,t in ylabels: L.append(rf"\node[left] at (0,{y}) {{{t}}};")
    for x,t in xlabels: L.append(rf"\node[below] at ({x},0) {{{t}}};")
    L.append(r"\end{scope}")
    return L
def write(name, panels):
    L=[r"\begin{tikzpicture}"]
    for p in panels: L+=p
    L.append(r"\end{tikzpicture}")
    open(name+".tikz","w").write("\n".join(L)+"\n")
UP=("(50,50)","(450,450)"); DN=("(50,450)","(450,50)")
LFT="Loanable Funds Version"; GDT="Goods Market Version"
# Equilibrium, both versions
write("ch-two-versions",[
  panel(0,LFT,"I (\\%)",[(*UP,"S (Savers)",(455,450)),(*DN,"D (Borrowers)",(455,50))],[(250,250)],[(250,"$I^*$")],[(250,"$Q^*$")]),
  panel(8.2,GDT,"Price (\\$)",[(*UP,"S (Borrowers)",(455,450)),(*DN,"D (Savers)",(455,50))],[(250,250)],[(250,"$P^*$")],[(250,"$Q^*$")])])
# Government borrows more, both versions
write("ch-government-borrowing",[
  panel(0,LFT,"I (\\%)",[(*UP,"S",(455,450)),(*DN,"D",(455,50)),("(150,450)","(500,100)","D$'$",(505,100))],[(250,250),(300,300)],[(250,"$I^*$"),(300,"$I'$")],[(250,"$Q^*$"),(310,"$Q'$")]),
  panel(8.2,GDT,"Price (\\$)",[(*UP,"S",(455,450)),(*DN,"D",(455,50)),("(150,50)","(500,400)","S$'$",(505,400))],[(250,250),(300,200)],[(250,"$P^*$"),(200,"$P'$")],[(250,"$Q^*$"),(310,"$Q'$")])])
# Single goods-market graphs
def single(name, curves, pts, yl, xl):
    write(name,[panel(0,"Bond Market","Price (\\$)",curves,pts,yl,xl)])
single("ch-supply-increase",[(*UP,"S",(455,450)),(*DN,"D",(455,50)),("(150,50)","(500,400)","S$'$",(505,400))],[(250,250),(300,200)],[(250,"$P^*$"),(200,"$P'$")],[(250,"$Q^*$"),(310,"$Q'$")])
single("ch-demand-increase",[(*UP,"S",(455,450)),(*DN,"D",(455,50)),("(150,500)","(500,150)","D$'$",(505,150))],[(250,250),(325,325)],[(250,"$P^*$"),(325,"$P'$")],[(250,"$Q^*$"),(325,"$Q'$")])
single("ch-inflation-increase",[(*UP,"S",(455,450)),(*DN,"D",(455,50)),("(150,50)","(500,400)","S$'$",(505,400)),("(0,400)","(350,50)","D$'$",(355,50))],[(250,250),(250,150)],[(250,"$P^*$"),(150,"$P'$")],[(250,"$Q^*$")])
