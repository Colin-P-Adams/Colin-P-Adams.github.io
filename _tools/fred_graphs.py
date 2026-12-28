"""Download FRED data and write the TikZ line graphs for Classical Economics (RGDP),
Money and the Federal Reserve (M1/M2, rates) and Yield Curve (10-year minus 3-month spread).

Usage: python3 _tools/fred_graphs.py
Then:  cd _figures/money-and-banking/money-and-the-federal-reserve-chapter &&
       sh ../../build.sh ../../../images/money-and-banking/money-and-the-federal-reserve
       cd _figures/money-and-banking/yield-curve-chapter &&
       sh ../../build.sh ../../../images/money-and-banking/yield-curve
"""
import csv, io, os, urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{REPO}/_figures/money-and-banking/money-and-the-federal-reserve-chapter"
BASE = "https://fred.stlouisfed.org/graph/fredgraph.csv?id="


def fred(query, start):
    text = urllib.request.urlopen(BASE + query, timeout=60).read().decode()
    rows = list(csv.reader(io.StringIO(text)))[1:]
    out = []
    for d, v in rows:
        if d >= start and v not in ("", "."):
            y, m = int(d[:4]), int(d[5:7])
            out.append((y + (m - 1) / 12, float(v)))
    return out


def path(data, fx, fy):
    return " -- ".join(f"({fx(t):.1f},{fy(v):.1f})" for t, v in data)


def last_month(data):
    t = data[-1][0]
    return f"{['January','February','March','April','May','June','July','August','September','October','November','December'][round((t % 1) * 12)]} {int(t)}"


def rates():
    unemp = fred("UNRATE", "1971-04")
    mort = fred("MORTGAGE30US&fq=Monthly&fam=avg", "1971-04")
    infl = fred("CPIAUCSL&transformation=pc1", "1971-04")
    fx = lambda t: 60 + (t - 1971) * 480 / 56
    fy = lambda v: (v + 5) * 20
    L = [r"\begin{tikzpicture}[xscale=0.022, yscale=0.012]"]
    for g in range(0, 25, 5):
        L.append(rf"\draw[very thin, gray!40] (60,{fy(g):.0f}) -- (540,{fy(g):.0f});")
        L.append(rf"\node[left] at (60,{fy(g):.0f}) {{{g}\%}};")
    L.append(r"\draw[thick] (60,0) -- (60,500);")
    L.append(rf"\draw[thick] (60,0) -- (540,0);")
    L.append(rf"\draw[gray] (60,{fy(0):.0f}) -- (540,{fy(0):.0f});")
    for y in range(1975, 2030, 10):
        L.append(rf"\draw[thick] ({fx(y):.0f},0) -- ({fx(y):.0f},-12) node[below] {{{y}}};")
    L.append(r"\draw[thick, black] " + path(mort, fx, fy) + ";")
    L.append(r"\draw[thick, color={rgb,255:red,59;green,96;blue,100}, dashed] " + path(unemp, fx, fy) + ";")
    L.append(r"\draw[thick, color={rgb,255:red,190;green,110;blue,40}, densely dotted] " + path(infl, fx, fy) + ";")
    # Key
    for i, (style, name) in enumerate([("black", "30-year mortgage rate"),
                                        ("color={rgb,255:red,59;green,96;blue,100}, dashed", "Unemployment rate"),
                                        ("color={rgb,255:red,190;green,110;blue,40}, densely dotted", "Inflation rate")]):
        y = 480 - i * 40
        L.append(rf"\draw[thick, {style}] (240,{y}) -- (270,{y});")
        L.append(rf"\node[anchor=west] at (272,{y}) {{{name}}};")
    L.append(r"\node[rotate=90] at (-15,250) {Percent};")
    L.append(r"\end{tikzpicture}")
    open(f"{OUT}/ch-rates.tikz", "w").write("\n".join(L) + "\n")
    return last_month(unemp)


def money():
    m1 = fred("M1SL", "1959-01")
    m2 = fred("M2SL", "1959-01")
    fx = lambda t: 60 + (t - 1959) * 480 / 68
    fy = lambda v: v / 1000 * 20
    L = [r"\begin{tikzpicture}[xscale=0.022, yscale=0.012]"]
    for g in range(0, 30, 5):
        L.append(rf"\draw[very thin, gray!40] (60,{fy(g*1000):.0f}) -- (540,{fy(g*1000):.0f});")
        L.append(rf"\node[left] at (60,{fy(g*1000):.0f}) {{\${g}}};")
    L.append(r"\draw[thick] (60,0) -- (60,500);")
    L.append(r"\draw[thick] (60,0) -- (540,0);")
    for y in range(1960, 2030, 10):
        L.append(rf"\draw[thick] ({fx(y):.0f},0) -- ({fx(y):.0f},-12) node[below] {{{y}}};")
    L.append(r"\draw[thick, black] " + path(m2, fx, fy) + ";")
    L.append(r"\draw[thick, color={rgb,255:red,59;green,96;blue,100}, dashed] " + path(m1, fx, fy) + ";")
    L.append(r"\draw[thick, black] (90,460) -- (120,460); \node[anchor=west] at (122,460) {M2};")
    L.append(r"\draw[thick, color={rgb,255:red,59;green,96;blue,100}, dashed] (90,420) -- (120,420); \node[anchor=west] at (122,420) {M1};")
    L.append(r"\node[rotate=90] at (-15,250) {\$ trillions};")
    L.append(r"\end{tikzpicture}")
    open(f"{OUT}/ch-money-supply.tikz", "w").write("\n".join(L) + "\n")
    return last_month(m1)


def rgdp():
    gdp = fred("GDPC1", "1947-01")
    # Data for the interactive chart (assets/js/time-chart.js)
    out = f"{REPO}/images/money-and-banking/classical-economics/rgdp.json"
    rows = [[f"{int(t)}-{round((t % 1) * 12) + 1:02d}", v] for t, v in gdp]
    import json
    open(out, "w").write(json.dumps(rows, separators=(",", ":")))
    growth = fred("A191RL1Q225SBEA", "1947-01")
    rows = [[f"{int(t)}-{round((t % 1) * 12) + 1:02d}", v] for t, v in growth]
    open(out.replace("rgdp.json", "rgdp-growth.json"), "w").write(json.dumps(rows, separators=(",", ":")))
    # Static fallback graph (shown only if JavaScript is off)
    fx = lambda t: 60 + (t - 1947) * 480 / 80
    fy = lambda v: v / 1000 * 18
    L = [r"\begin{tikzpicture}[xscale=0.022, yscale=0.012]"]
    for g in range(0, 30, 5):
        L.append(rf"\draw[very thin, gray!40] (60,{fy(g*1000):.0f}) -- (540,{fy(g*1000):.0f});")
        L.append(rf"\node[left] at (60,{fy(g*1000):.0f}) {{\${g}}};")
    L.append(r"\draw[thick] (60,0) -- (60,500);")
    L.append(r"\draw[thick] (60,0) -- (540,0);")
    for y in range(1950, 2030, 10):
        L.append(rf"\draw[thick] ({fx(y):.0f},0) -- ({fx(y):.0f},-12) node[below] {{{y}}};")
    L.append(r"\draw[thick, color={rgb,255:red,59;green,96;blue,100}] " + path(gdp, fx, fy) + ";")
    L.append(r"\node[rotate=90] at (-15,250) {RGDP (\$ trillions)};")
    L.append(r"\end{tikzpicture}")
    open(f"{REPO}/_figures/money-and-banking/classical-economics/rgdp.tikz", "w").write("\n".join(L) + "\n")
    t = gdp[-1][0]
    return f"Q{round((t % 1) * 4) + 1} {int(t)}"


def spread():
    """10-year minus 3-month Treasury spread, monthly, with recessions (USREC)."""
    import json
    # FRED's own monthly spread (T10Y3MM) starts in 1982; before that, GS10 - TB3MS
    g, b = dict(fred("GS10", "1960-01")), dict(fred("TB3MS", "1960-01"))
    data = [(t, round(g[t] - b[t], 2)) for t in sorted(g) if t in b and t < 1982]
    data += fred("T10Y3MM", "1982-01")
    rec, cur = [], None
    for t, v in fred("USREC", "1960-01"):
        if v == 1:
            cur = [cur[0] if cur else t, t]
        elif cur:
            rec.append(cur); cur = None
    ym = lambda t: f"{int(t + 1e-9)}-{round((t % 1) * 12) + 1:02d}"
    out = f"{REPO}/images/money-and-banking/yield-curve"
    os.makedirs(out, exist_ok=True)
    open(f"{out}/spread.json", "w").write(json.dumps([[ym(t), v] for t, v in data], separators=(",", ":")))
    open(f"{out}/recessions.json", "w").write(json.dumps([[ym(a), ym(z)] for a, z in rec], separators=(",", ":")))
    # Static fallback graph (shown only if JavaScript is off)
    fx = lambda t: 60 + (t - 1960) * 480 / 70
    fy = lambda v: 200 + v * 50
    L = [r"\begin{tikzpicture}[xscale=0.022, yscale=0.012]"]
    for a, z in rec:
        L.append(rf"\fill[gray!25] ({fx(a):.1f},0) rectangle ({fx(z + 1/12):.1f},500);")
    for v in range(-4, 7, 2):
        L.append(rf"\draw[very thin, gray!40] (60,{fy(v):.0f}) -- (540,{fy(v):.0f});")
        L.append(rf"\node[left] at (60,{fy(v):.0f}) {{${v}\%$}};")
    L.append(r"\draw[gray] (60,200) -- (540,200);")
    L.append(r"\draw[thick] (60,0) -- (60,500);")
    L.append(r"\draw[thick] (60,0) -- (540,0);")
    for y in range(1960, 2031, 10):
        L.append(rf"\draw[thick] ({fx(y):.0f},0) -- ({fx(y):.0f},-12) node[below] {{{y}}};")
    L.append(r"\draw[thick, color={rgb,255:red,59;green,96;blue,100}] " + path(data, fx, fy) + ";")
    L.append(r"\node[rotate=90] at (-15,250) {10-year minus 3-month (\%)};")
    L.append(r"\end{tikzpicture}")
    d = f"{REPO}/_figures/money-and-banking/yield-curve-chapter"
    os.makedirs(d, exist_ok=True)
    open(f"{d}/ch-spread.tikz", "w").write("\n".join(L) + "\n")
    return last_month(data)


if __name__ == "__main__":
    print("Spread through", spread())
    print("RGDP through", rgdp())
    print("Rates through", rates())
    print("M1 and M2 through", money())
