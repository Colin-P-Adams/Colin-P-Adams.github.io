"""Convert the practice problem sets in Colin's master LaTeX doc into the website's
practice problem includes (_includes/money-and-banking/problems/<chapter>.md) and
TikZ figure files (_figures/money-and-banking/<chapter>/*.tikz).

Usage:  python3 _tools/convert_problems.py PATH/TO/Money_and_Banking_Practice_Problems.tex
Then:   cd _figures/money-and-banking/<chapter> && sh ../../build.sh ../../../images/money-and-banking/<chapter>

Classical Economics is NOT regenerated (its include was edited by hand). See CLAUDE.md.
POSTPROCESS below re-applies edits made on the website after conversion.
"""
import re, os, sys, subprocess

SRC = sys.argv[1] if len(sys.argv) > 1 else "Money_and_Banking_Practice_Problems.tex"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


BUY_ONLY = [
    ("3. A month later, the price has risen to &#36;0.65 and you sell all 150 Yes contracts. How much do you receive after fees? What is your total profit?",
     "3. A month later, the Yes price has risen to &#36;0.65. To lock in your gain, you buy 150 No contracts at &#36;0.35 each. How much do you spend on this trade, including fees? What is your total profit?"),
    (r"""3. $$\text{Fee} = 0.07\times150\times0.65\times(1-0.65) = \$2.38875 \approx \$2.39$$

   $$
   150\times\$0.65 - \$2.39 = \$97.50 - \$2.39 = \$95.11
   $$

   $$
   \text{Profit} = \$95.11 - \$65.56 = \$29.55
   $$""",
     r"""3. $$\text{Fee} = 0.07\times150\times0.35\times(1-0.35) = \$2.38875 \approx \$2.39$$

   $$
   150\times\$0.35 + \$2.39 = \$52.50 + \$2.39 = \$54.89
   $$

   You now hold 150 Yes and 150 No contracts, so you receive $$150\times\$1 = \$150$$ no matter what happens.

   $$
   \text{Profit} = \$150 - \$65.56 - \$54.89 = \$29.55
   $$"""),
    ("1. Should you buy or sell Yes contracts? Explain.\n2. What is your expected profit if you sell 200 of these contracts?",
     "1. Should you buy Yes or No contracts? Explain.\n2. What is your expected profit if you buy 200 of these contracts?"),
    (r"1. Sell Yes contracts, since $$b = 0.25 < p = 0.40$$. You think inflation is less likely to exceed 3% than the market does.",
     r"1. Buy No contracts (at $$\$1 - \$0.40 = \$0.60$$ each), since $$b = 0.25 < p = 0.40$$. You think inflation is less likely to exceed 3% than the market does."),
    (r"2. $$E[\textit{Profit of selling Yes}] = p - b = 0.40 - 0.25 = \$0.15$$ per contract",
     r"2. $$E[\text{Profit of buying No}] = p - b = 0.40 - 0.25 = \$0.15$$ per contract"),
    ("Should you buy or sell Yes contracts?", "Should you buy Yes or No contracts?"),
    ("2. Traders would sell Yes contracts instead of buying them.", "2. Traders would buy No contracts instead of Yes contracts."),
    ("finish the year higher than it started?” is selling for &#36;0.55.", "finish the year higher than it started?” trades at &#36;0.55."),
    ("Senate race?” which sells for &#36;0.60.", "Senate race?” which trades at &#36;0.60."),
]


def postprocess(slug, md):
    """Website-only edits that the LaTeX master may not have yet."""
    if slug == "prediction-markets":
        # Beliefs are b (not q); fee formula uses upright text like the chapter.
        md = re.sub(r"\$\$.*?\$\$", lambda m: re.sub(r"(?<![\\A-Za-z])q(?![A-Za-z])", "b", m.group(0)), md, flags=re.S)
        for w in ["Fee", "Number of Contracts", "Price", "Profit"]:
            md = md.replace("\\textit{%s}" % w, "\\text{%s}" % w)
        # Buying only (no selling) after the four trades are introduced; see CLAUDE.md.
        for old, new in BUY_ONLY:
            if old in md:
                md = md.replace(old, new)
            else:
                print("WARNING: buy-only edit not applied:", old[:60])
        # New selling problems (added Dec 2026) keep selling wording.
        md = md.replace(r"\textit{Profit of selling Yes}", r"\text{Profit of selling Yes}")
    if slug == "federal-reserve-and-money-supply":
        md = md.replace("4. Kevin Warsh,", "4. As of 2027, Kevin Warsh,")
    if slug == "keynesian-economics":
        md = md.replace("2. A budget deficit. The US federal government has had",
                        "2. A budget deficit. As of 2027, the US federal government has had")
    return md

SECTIONS = {
    "Keynesian Economics": "keynesian-economics",
    "Federal Reserve and Money Supply": "federal-reserve-and-money-supply",
    "Monetary Policy": "monetary-policy",
    "Federal Funds Market": "federal-funds-market",
    "Time Value of Money": "time-value-of-money",
    "Bonds": "bonds",
    "Yield Curve": "yield-curve",
    "Stocks": "stocks",
    "Active vs Passive Investing and the EMH": "active-vs-passive-investing",
    "Prediction Markets": "prediction-markets",
}

tex = open(SRC).read()
# strip comments (unescaped %)
tex = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in tex.split("\n"))


def find_env_end(s, name, start):
    """start = index just after \\begin{name}...; return (index of \\end{name}, index after it)."""
    pat = re.compile(r"\\(begin|end)\{" + re.escape(name) + r"\}")
    depth = 1
    for m in pat.finditer(s, start):
        depth += 1 if m.group(1) == "begin" else -1
        if depth == 0:
            return m.start(), m.end()
    raise ValueError("unclosed " + name)


def read_group(s, i):
    """s[i] == '{'; return (content, index after closing brace)."""
    assert s[i] == "{", s[i:i + 30]
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            d += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
    raise ValueError


def read_opt(s, i):
    """If s[i]=='[' return (content, after) handling nested braces/brackets."""
    if i < len(s) and s[i] == "[":
        d = 0
        for j in range(i, len(s)):
            if s[j] in "[{":
                d += 1
            elif s[j] in "]}":
                d -= 1
                if d == 0:
                    return s[i + 1:j], j + 1
    return None, i


def split_items(body):
    """Split at depth-0 \\item."""
    items, depth, last = [], 0, None
    for m in re.finditer(r"\\(begin|end)\{[^}]*\}|\\item\b", body):
        t = m.group(0)
        if t.startswith("\\begin"):
            depth += 1
        elif t.startswith("\\end"):
            depth -= 1
        elif depth == 0:
            if last is not None:
                items.append(body[last:m.start()])
            last = m.end()
    if last is not None:
        items.append(body[last:])
    out = []
    for it in items:
        opt, k = read_opt(it.lstrip(), 0)
        out.append(it.lstrip()[k:] if opt is not None else it)
    return out


# ---------------- inline conversion ----------------
MATH = []


def protect_math(s):
    def rep(m):
        MATH.append(m.group(1))
        return "\x00M%d\x00" % (len(MATH) - 1)
    s = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", rep, s, flags=re.S)
    s = re.sub(r"\\\((.+?)\\\)", rep, s, flags=re.S)
    s = re.sub(r"\\\[(.+?)\\\]", rep, s, flags=re.S)
    return s


def fixcomma(m):
    return re.sub(r"(\d),(?=\d)", r"\1{,}", m)


def unprotect(s):
    return re.sub(r"\x00M(\d+)\x00", lambda m: "$$" + fixcomma(MATH[int(m.group(1))].strip()) + "$$", s)


def cmd_sub(s, cmd, fn):
    while True:
        m = re.search(r"\\" + cmd + r"\s*\{", s)
        if not m:
            return s
        c, end = read_group(s, m.end() - 1)
        s = s[:m.start()] + fn(c) + s[end:]


def inline(s):
    s = protect_math(s)
    s = cmd_sub(s, "textbf", lambda c: "**" + c.strip() + "**")
    s = cmd_sub(s, "textit", lambda c: "*" + c.strip() + "*")
    s = cmd_sub(s, "emph", lambda c: "*" + c.strip() + "*")
    s = cmd_sub(s, "underline", lambda c: "<u>" + c + "</u>")
    s = cmd_sub(s, "uline", lambda c: "<u>" + c + "</u>")
    s = cmd_sub(s, "text", lambda c: c)
    s = cmd_sub(s, "href", lambda c: c)
    s = cmd_sub(s, "url", lambda c: "<" + c + ">")
    s = re.sub(r"\{\\bfseries\s*(.*?)\}", r"**\1**", s)
    s = re.sub(r"\{\\(it|itshape)\s*(.*?)\}", r"*\2*", s)
    for a, b in [("{,}", ","), ("``", "\u201c"), ("''", "\u201d"), ("`", "\u2018"), ("---", ", "), ("--", "\u2013"),
                 ("\\ldots", "\u2026"), ("\\dots", "\u2026"), ("\\%", "%"), ("\\$", "&#36;"), ("\\&", "&amp;"),
                 ("\\#", "#"), ("\\_", "\\_"), ("~", " "), ("\\Rightarrow", "\u21d2"), ("\\dagger", "\u2020"),
                 ("\\times", "\u00d7"), ("\\approx", "\u2248")]:
        s = s.replace(a, b)
    # an opening straight quote after ``x" pattern: "..." left from ``fix"
    s = re.sub(r'\u201c([^"\u201d]*)"', "\u201c\\1\u201d", s)
    s = re.sub(r"\\(newpage|noindent|centering|hfill|null|par|medskip|smallskip|bigskip|clearpage)\b\s*", "", s)
    s = re.sub(r"\\vspace\*?\{[^}]*\}", "", s)
    s = re.sub(r"\\\\(\[[^\]]*\])?", "<br>", s)
    s = unprotect(s)
    s = re.sub(r"[ \t]+", " ", s)
    return s


# ---------------- figures ----------------
class Ctx:
    def __init__(self, slug):
        self.slug = slug
        self.n = 0
        self.figdir = f"{REPO}/_figures/money-and-banking/{slug}"
        os.makedirs(self.figdir, exist_ok=True)


def figure(ctx, opts, body, label):
    ctx.n += 1
    name = f"{label}-fig{ctx.n}"
    alt = ""
    m = re.search(r"alt=\{", opts)
    if m:
        alt, e = read_group(opts, m.end() - 1)
        opts = (opts[:m.start()] + opts[e:]).strip().strip(",").replace(",,", ",").strip()
    alt = alt.replace("``", "\u201c").replace('"', "\u201d").replace("\\%", "%").replace("\\$", "$")
    alt = re.sub(r"\s+", " ", alt).strip()
    with open(f"{ctx.figdir}/{name}.tikz", "w") as f:
        f.write("\\begin{tikzpicture}[" + opts + "]\n" + body.strip("\n") + "\n\\end{tikzpicture}\n")
    altq = alt.replace("&", "&amp;").replace('"', "&quot;")
    return f'<figure><img src="/images/money-and-banking/{ctx.slug}/{name}.svg" alt="{altq}"></figure>'


# ---------------- tables ----------------
def table(tab):
    tab = re.sub(r"\\(toprule|midrule|bottomrule|hline)", "", tab)
    rows = [r.strip() for r in re.split(r"\\\\", tab) if r.strip()]
    rows = [[inline(c).strip() for c in re.split(r"(?<!\\)&", r)] for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "|".join([":---:"] * len(rows[0])) + "|"]
    for r in rows[1:]:
        out.append("| " + " | ".join(r) + " |")
    return out


# ---------------- block conversion ----------------
def blocks(ctx, s, label, top_parts):
    """Return list of markdown lines (unindented)."""
    out, para = [], []

    def flush():
        t = inline(" ".join(x.strip() for x in para)).strip()
        para.clear()
        if t:
            out.append(t)
            out.append("")

    pos = 0
    pat = re.compile(r"\\begin\{(enumerate|itemize|center|table|tabular|tikzpicture|align\*|minipage|equation\*)\}")
    while True:
        m = pat.search(s, pos)
        chunk = s[pos:m.start() if m else len(s)]
        # paragraph breaks
        pieces = re.split(r"\n\s*\n", chunk)
        for k, p in enumerate(pieces):
            if k > 0:
                flush()
            if p.strip():
                para.append(p)
        if not m:
            break
        env = m.group(1)
        after = m.end()
        opt, after = read_opt(s, after)
        if env in ("tabular", "minipage"):
            if s[after] == "{":
                _, after = read_group(s, after)
        if env == "minipage" and s[after] == "{":
            _, after = read_group(s, after)
        e0, e1 = find_env_end(s, env, after)
        inner = s[after:e0]
        flush()
        if env in ("enumerate", "itemize"):
            items = split_items(inner)
            for i, it in enumerate(items, 1):
                sub = blocks(ctx, it, f"{label}{chr(96 + i)}", False)
                while sub and sub[-1] == "":
                    sub.pop()
                marker = f"{i}. " if env == "enumerate" else "- "
                ind = " " * len(marker)
                if not sub:
                    sub = [""]
                first = True
                for line in sub:
                    if first:
                        out.append(marker + line)
                        first = False
                    else:
                        out.append(ind + line if line else "")
            if env == "enumerate" and top_parts:
                out.append("{: .parts}")
            out.append("")
        elif env == "tikzpicture":
            out.append(figure(ctx, opt or "", inner, label))
            out.append("")
        elif env == "tabular":
            out.extend(table(inner))
            out.append("")
        elif env in ("align*", "equation*"):
            body = inner.strip()
            if env == "align*":
                body = "\\begin{aligned}\n" + body + "\n\\end{aligned}"
            out.append("$$")
            out.extend(fixcomma(body).split("\n"))
            out.append("$$")
            out.append("")
        else:  # center, table, minipage: recurse
            # resizebox wrappers
            inner2 = re.sub(r"\\resizebox\{[^}]*\}\{[^}]*\}\{", "", inner)
            if inner2 != inner:
                inner2 = inner2[::-1].replace("}", "", 1)[::-1]
            out.extend(blocks(ctx, inner2, label, top_parts))
        pos = e1
    flush()
    # collapse blank runs
    res = []
    for l in out:
        if l == "" and res and res[-1] == "":
            continue
        res.append(l.rstrip())
    return res


def problem_md(ctx, n, q, a):
    ql = blocks(ctx, q, f"q{n}", True)
    al = blocks(ctx, a, f"a{n}", True)
    for L in (ql, al):
        while L and L[0] == "":
            L.pop(0)
        while L and L[-1] == "":
            L.pop()
    if ql and not ql[0].startswith(("1. ", "- ", "<figure", "|", "$$")):
        ql[0] = f"**{n}.** " + ql[0]
    else:
        ql.insert(0, f"**{n}.**")
        ql.insert(1, "")
    lines = ['<div class="problem" markdown="1">', ""] + ql + [
        "",
        '<details class="answer-toggle" markdown="1">',
        '<summary><span class="when-closed">Show answer</span><span class="when-open">Hide answer</span></summary>',
        '<div class="answer" markdown="1">', ""] + al + ["", "</div>", "</details>", "</div>", ""]
    return "\n".join(lines)


tex = re.sub(r"(?<!\\)\\\[(.+?)\\\]", lambda m: "\\begin{equation*}" + m.group(1) + "\\end{equation*}", tex, flags=re.S)
secs = re.split(r"\\section\{", tex)
for sec in secs[1:]:
    title, _ = read_group("{" + sec, 0)
    if title not in SECTIONS:
        continue
    slug = SECTIONS[title]
    ctx = Ctx(slug)
    for f in os.listdir(ctx.figdir):
        os.remove(os.path.join(ctx.figdir, f))
    qs = re.search(r"\\begin\{questions\}", sec)
    q0, q1 = find_env_end(sec, "questions", qs.end())
    as_ = re.search(r"\\begin\{answers\}", sec)
    a0, a1 = find_env_end(sec, "answers", as_.end())
    Q = split_items(sec[qs.end():q0])
    A = split_items(sec[as_.end():a0])
    assert len(Q) == len(A), (title, len(Q), len(A))
    md = postprocess(slug, "\n".join(problem_md(ctx, i + 1, q, a) for i, (q, a) in enumerate(zip(Q, A))))
    with open(f"{REPO}/_includes/money-and-banking/problems/{slug}.md", "w") as f:
        f.write(md)
    print(title, len(Q), ctx.n)
