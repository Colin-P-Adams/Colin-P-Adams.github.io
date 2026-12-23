"""Writes the Yield Curve chapter graphs (ch-spread.tikz comes from _tools/fred_graphs.py).
Run: python3 make.py && sh ../../build.sh ../../../images/money-and-banking/yield-curve"""
import math

def panel(ox, title, ylab, curves, pts, ylabels, xlabels, extra=()):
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
    L += list(extra)
    L.append(r"\end{scope}")
    return L

def write(name, panels):
    L=[r"\begin{tikzpicture}"]
    for p in panels: L+=p
    L.append(r"\end{tikzpicture}")
    open(name+".tikz","w").write("\n".join(L)+"\n")

UP=("(50,50)","(450,450)"); DN=("(50,450)","(450,50)")
S=(*UP,"S",(455,450)); D=(*DN,"D",(455,50))
S_R=("(150,50)","(500,400)","S$'$",(505,400)); S_L=("(0,100)","(400,500)","S$'$",(405,500))
D_R=("(150,500)","(500,150)","D$'$",(505,150)); D_L=("(0,400)","(350,50)","D$'$",(355,50))
P="Price (\\$)"

# Expectations hypothesis: demand for 1-year bonds rises, demand for 2-year bonds falls
write("ch-expectations-markets",[
  panel(0,"1-Year Bonds",P,[S,D,D_R],[(250,250),(325,325)],[(250,"$P^*$"),(325,"$P'$")],[(250,"$Q^*$"),(325,"$Q'$")]),
  panel(8.2,"2-Year Bonds",P,[S,D,D_L],[(250,250),(200,200)],[(250,"$P^*$"),(200,"$P'$")],[(250,"$Q^*$"),(190,"$Q'$")])])

# Recession expected: short-term bonds lose, long-term bonds gain
write("ch-short-long",[
  panel(0,"Short-Term Bonds",P,[S,D,S_R,D_L],[(250,250),(250,150)],[(250,"$P^*$"),(150,"$P'$")],[(250,"$Q^*$")]),
  panel(8.2,"Long-Term Bonds",P,[S,D,S_L,D_R],[(250,250),(250,350)],[(250,"$P^*$"),(350,"$P'$")],[(250,"$Q^*$")])])

# Quantitative easing, portfolio theory: the Fed takes bonds off the market
write("ch-qe-portfolio",[
  panel(0,"Bond Market",P,[S,D,S_L],[(250,250),(200,300)],[(250,"$P^*$"),(300,"$P'$")],[(250,"$Q^*$"),(200,"$Q'$"),(140,"$Q^\\dagger$")],
        extra=[r"\filldraw[black] (150,250) circle (6pt);", r"\draw[dashed, thick] (150,250) -- (150,0);"])])

# Yield curves
FY=65  # y per 1% yield
X0,X1=40,460
def curve(a,b,style,lab,k=0.006,labdy=0):
    f=lambda x: a+(b-a)*(1-math.exp(-k*(x-X0)))/(1-math.exp(-k*(X1-X0)))
    pts=" -- ".join(f"({x},{f(x)*FY:.1f})" for x in range(X0,X1+1,10))
    return [rf"\draw[{style}] {pts};", rf"\node[anchor=west] at ({X1+5},{b*FY+labdy:.0f}) {{{lab}}};"]
def yc(ox, title, curves, ylabels=(), extra=()):
    L=[rf"\begin{{scope}}[xshift={ox}cm, scale=0.01]",
       rf"\node[font=\bfseries] at (250,545) {{{title}}};",
       r"\draw[thick,->] (0,0) -- (0,500) node[above] {Yield (\%)};",
       r"\draw[thick,->] (0,0) -- (500,0) node[right] {Time to Maturity};",
       rf"\node[below] at ({X0},0) {{1 yr}};", rf"\node[below] at ({X1},0) {{30 yr}};"]
    for c in curves: L+=c
    for v,x in ylabels:
        L.append(rf"\draw[dashed, thin] (0,{v*FY:.0f}) -- ({x},{v*FY:.0f});")
        L.append(rf"\node[left] at (0,{v*FY:.0f}) {{{v:.1f}\%}};")
    L+=list(extra)
    L.append(r"\end{scope}")
    return L
EXP="dashed, very thick, gray"
def premium(x, lo, hi):
    return [rf"\draw[<->, thick] ({x},{lo*FY+4:.0f}) -- ({x},{hi*FY-4:.0f});",
            rf"\node[left, align=right, font=\small] at ({x-5},{(lo+hi)/2*FY:.0f}) {{Risk\\Premium}};"]
def ycf(a,b,k=0.006): return a+(b-a)*(1-math.exp(-k*(400-X0)))/(1-math.exp(-k*(X1-X0)))

write("ch-yc",[yc(0,"Yield Curve",[curve(2.5,4.5,"thick","YC")],[(2.5,X0),(4.5,X1)])])
write("ch-yc-constant",[yc(0,"Yield Curve",[curve(3.5,5.5,"thick","YC"),curve(3.5,3.5,EXP,"Expectations",labdy=-15)],[(3.5,X0),(5.5,X1)],premium(400,3.5,ycf(3.5,5.5)))])
write("ch-yc-premium",[yc(0,"Yield Curve",[curve(3.5,5.5,"thick","YC"),curve(3.5,4.5,"thick","YC$'$"),curve(3.5,3.5,EXP,"Expectations",labdy=-15)],[(3.5,X0),(4.5,X1),(5.5,X1)])])
write("ch-yc-rising",[yc(0,"Yield Curve",[curve(3.5,6.5,"thick","YC"),curve(3.5,5.0,EXP,"Expectations")],[(3.5,X0),(5.0,X1),(6.5,X1)])])
write("ch-yc-falling",[yc(0,"Yield Curve",[curve(3.5,3.5,"thick","YC"),curve(3.5,2.5,EXP,"Expectations")],[(2.5,X1),(3.5,X0)])])
write("ch-yc-inverted",[yc(0,"Yield Curve",[curve(4.5,3.5,"thick","YC"),curve(4.5,2.0,EXP,"Expectations")],[(2.0,X1),(3.5,X1),(4.5,X0)])])

# Quantitative easing, signaling theory: long-term bonds and the yield curve
write("ch-qe-signal",[
  panel(0,"Long-Term Bonds",P,[S,D,S_L],[(250,250),(200,300)],[(250,"$P^*$"),(300,"$P'$")],[(250,"$Q^*$"),(200,"$Q'$")]),
  yc(8.2,"Yield Curve",[curve(3.0,5.0,"thick","YC",labdy=8),curve(3.0,4.0,"thick","YC$'$"),curve(3.0,3.0,EXP,"Expectations",labdy=8),curve(3.0,2.0,EXP,"Expectations$'$",labdy=-8)])])
