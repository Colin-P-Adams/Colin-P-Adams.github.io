# Guide for Claude: colinpadams.com (Colin Adams)

Colin's academic website (GitHub Pages, AcademicPages / Minimal Mistakes theme), live at https://colinpadams.com.
The current project is the **Money and Banking online textbook** at `/money-and-banking/`, built from Colin's lecture
notes and his practice problems. This file is excluded from the site build (`_config.yml` → `exclude`).

## Colin's rules (always follow)

0. **Keep this file up to date.** Whenever a significant change is made (a new rule or preference from Colin, a new
   chapter, a change to how the book is built or laid out, a new tool or gotcha), update this file in the same commit.
1. **Writing style:** no em dashes anywhere. Concise, direct, confident. No filler, no redundancy between sections.
2. **Show before changing the look.** For any visual or layout change, build locally and send preview screenshots
   (before and after) first, then publish once Colin says yes. Number your options and thoughts.
3. **Phones must not change** unless Colin asks. The mobile layout is approved as is.
4. **Keep few font styles and sizes.** The "On This Page" box uses the same font, size, weight and color as the
   chapter list on the left.
5. **Accessibility may never change how the page looks.** Alt text, ARIA labels and hidden screen reader text are
   fine; anything visible is not (e.g., the footer's #777 gray was left as is). Every figure needs descriptive alt
   text.
6. **Colin trusts Claude to commit and push website changes** once he has approved them. Push to `master` (live) and
   `money-and-banking-book` together; verify on the live site afterward.

## Textbook content rules

- **Use only terms from Colin's lecture notes.** Don't introduce new jargon. Where the notes have a mistake, fix it
  and tell Colin.
- **The book is shorter than the lecture notes.** The notes hold everything Colin might say in class. In the book,
  keep the 2 or 3 best examples in any list, not all of them.
- **Use different numbers than the lecture notes and the practice problems** in every worked example (dollar amounts, rates and years, including ones that give the same answer), so students see a new example.
  Real-world facts and rules stay as they are (e.g., Kalshi's 0.07 fee, Polymarket's $750 bond, real cases).
- **Future-proof.** Prefer generic wording ("the next presidential election", "the Chair of the Fed"). A fact that
  can change gets "as of 2027", written in the present tense ("As of 2027, 39 states allow…"). Historical events keep their real dates (e.g., "confirmed in May 2026").
- **Drop unneeded "The"** in titles and headings (e.g., "Basics", "Yield Curve", "Federal Funds Market").
- **Notation:** in Prediction Markets, the price is $$p$$ and a trader's belief is $$b$$ (not $$q$$).
- **P\*:** $$P^*$$ is the current market price, not only the equilibrium price, so surplus and shortage graphs use $$P^*$$ too.
  Labor market graphs use $$W^*$$ for the wage actually paid; the solid line labeled $$MW$$ is the minimum wage. When it
  binds, $$W^* = MW$$.
  Graphs that illustrate a worked example show its numbers on the labels (e.g., $$P^* = \$80$$).
- **Trades:** Prediction Markets lists all four trades (buy Yes, sell Yes, buy No, sell No) in Pricing Contracts.
  Colin dropped the "from here on we only talk about buying" rule (Dec 11, 2026); the chapter no longer says it.
  The original practice problems use buy-only wording (now in the LaTeX master itself, Dec 21, 2026). Five problems
  added Dec 21, 2026 deliberately use selling Yes (2, 6, 7) and selling No (4, 8), mixed in with the buying
  problems; keep their selling wording. Colin was given the full updated Prediction Markets section to paste into Overleaf (Dec 21, 2026).
- **Chapter numbers are automatic** (like LaTeX). They come from the order of entries marked `chapter: true` under
  `money-and-banking` in `_data/navigation.yml`. To add, remove or reorder chapters, edit only that list (and the
  Table of Contents order in `index.md` / practice problems page order if needed). Page `title:` is the plain name
  ("Prediction Markets"); the page heading, browser tab, sidebar, Table of Contents, All Practice Problems headings,
  section numbers (N.1) and chapter links all add the number. Helpers: `_includes/money-and-banking/chapter-number`
  (sets `chapter_number`), `page-title` (sets `page_title`, used by `_layouts/single.html` and `_includes/seo.html`).
  A hidden chapter (commented out in the navigation) gets no number.
- **Chapter references:** never type "Chapter N" anywhere. Use
  `{% include money-and-banking/chapter page="<slug>" %}` for a link, add `title=true` for "Chapter N: Title" and
  `plain=true` for no link. A slug that isn't a numbered chapter prints "Chapter ??".
- **Math inside raw HTML** (footnotes, `<li>`): kramdown doesn't touch it, so `$$...$$` becomes display math. Use `\(...\)` there.
- **Equations** that stand alone go on their own line as a display block (`$$` on its own lines, blank line before).
  Kramdown turns `$$...$$` inside a sentence into inline math. Write `1{,}000` inside math so commas don't add space.
- **Key terms live in `_includes/money-and-banking/key-terms/<slug>.md`** (edit them there). Each chapter's
  `## Key Terms` section and the All Key Terms page (`/money-and-banking/key-terms/`) both include that file. When a new
  chapter gets key terms, add its section to `_pages/money-and-banking/key-terms.md`. The sidebar's last group is
  "Practice" (All Key Terms, All Practice Problems).
- **Link colors:** every link on the whole site uses the site's teal (`$link-color: $primary-color` in
  `_sass/_variables.scss`; visited links stay the same teal), never the default link blue.
- **Key terms** (section at the end of each chapter): alphabetical, `**Term**: definition`, Title Case, no final
  period. Bold each key term once, where the chapter first discusses it at length (not a passing first mention). The chapter's opening paragraph is a preview and does
  not count: bold the first mention after it. A bold list label counts as that
  bolding (don't bold the same term twice in a row). Don't define key terms in the text (the Key Terms list does that). Use the term and describe it informally in a
  sentence ("**Derivatives** are contracts whose value comes from something else"). Never "**Term**: formal definition."
  Open issue: a key term that is also a section heading is bold in the paragraph right after the heading (e.g.,
  Aggregate Demand). Colin wants to solve this later; leave it for now.
- **Bold only key terms.** No bold or italics for emphasis in the text. Bold labels that start a list item or a
  short example paragraph (e.g., **Primary market**:, **The Maduro raid.**) are allowed.
- **Section numbers:** the book layout sets the chapter number automatically (see above). CSS numbers every `##` section
  N.1, N.2, ... in the heading and the "On This Page" box. Subsections, Footnotes, Key Terms and Practice Problems
  are not numbered. Never type numbers into headings.
- **Footnotes:** in the text, `<sup class="fn-ref" id="fnref-N"><a href="#fn-N" aria-label="Footnote N">N</a></sup>`
  right after the punctuation. A `## Footnotes` section sits after the chapter content and before `## Key Terms`, as
  `<ol class="footnotes-list">` with `<li id="fn-N">text <a href="#fnref-N" class="fn-back" aria-label="Back to text">&#8617;&#xFE0E;</a></li>`.
  A script in `book.html` makes both links jump so the target sits below the top menu.
- **Some lecture material is left out of the book on purpose.** Don't add back an example Colin removed, or new material from
  his lecture notes to a finished chapter, without asking him.
- **Section names:** the Classical and Keynesian chapters both open with a section called Model Setup, with a subsection for
  each curve. Keynesian sections: Model Setup, Recessionary Gaps, Full Employment, Criticisms, Classical vs Keynesian Economics.
- **Shared examples and terms:** the coin flip bets appear in Keynesian Economics (risk aversion, why counter-cyclical policy
  smooths the economy; added Dec 22, 2026) and Time Value of Money (risk), with different numbers. Monetary Policy refers back to
  Chapter 3 instead of repeating them. Classical Economics' Long-Run Equilibrium section has the random walk and the RGDP graph
  (`rgdp.tikz`, from `_tools/fred_graphs.py`). Systematic and idiosyncratic risk are defined only in Time Value of Money; Active vs
  Passive Investing uses them without redefining them (not bold, no key terms).
- **Classical Economics SRAS/AD/LRAS style** is approved: an h3 heading, then the bold full name and definition.

## Practice problems

- Each chapter's problems live **once** in `_includes/money-and-banking/problems/<chapter>.md` and are included on
  the chapter page (under `## Practice Problems`, no intro line) and on the All Practice Problems page.
- Format: `<div class="problem">`, bold number, parts as a list with `{: .parts}` (shown as (a), (b)…), and one
  "Show answer" toggle per whole question (`<details class="answer-toggle">`).
- **Source:** Colin's master LaTeX doc `Money_and_Banking_Practice_Problems.tex` (Overleaf). Chapters 3-12 were
  generated with `python3 _tools/convert_problems.py <path to .tex>`, which also writes the figures' TikZ files.
  Running it again reproduces the current includes exactly; `postprocess()` in that script re-applies website-only
  edits (b instead of q, upright fee formula, buying only, "As of 2027" answers). Add any new website-only edit there too.
  Classical Economics is **not** regenerated (edited by hand). Money and Markets problems were written for the website
  (Dec 21, 2026) and are not in the LaTeX master or the PDF.
- The PDF version is `teaching/MoneyBanking.pdf` (from Colin's OneDrive
  `Teaching/2026/Money and Banking (Fall 2026)/Practice Materials/M+B Student Materials.pdf`). It is linked on the
  Teaching page ("Materials") and at the top of All Practice Problems. The PDF and LaTeX still use q and the older
  Fed chair and budget answers.

## How the textbook is built

| What | Where |
|---|---|
| Pages | `_pages/money-and-banking/*.md` (`index.md` = Table of Contents, `prologue.md`, one file per chapter, `practice-problems.md`) |
| Chapter list (left sidebar) | `_data/navigation.yml` → `money-and-banking` |
| Page defaults (layout `book`, no author profile, `sitemap: false`) | `_config.yml` → `defaults`, scope `_pages/money-and-banking` |
| Layout and scripts | `_layouts/book.html` |
| Styles | `_sass/_book.scss` (imported in `assets/css/main.scss`) |
| "On This Page" box | `_includes/money-and-banking/toc` (each page starts with `{% include money-and-banking/toc %}`) |
| Figures | TikZ sources in `_figures/money-and-banking/<chapter>/`, built to `images/money-and-banking/<chapter>/*.svg` |
| Sports betting map | `_figures/money-and-banking/prediction-markets-chapter/ch-sports-betting-map.mjs` (Node: `us-atlas`, `topojson-client`, `d3-geo`) |

- **Book layout:** the book opens on the Table of Contents (no separate home page for now). Left sidebar = chapter
  list. Right sidebar = "On This Page" box (sticky; highlights the section on screen and opens only its
  subsections). Hovering a section shows its subsections in a pop-out panel to the right of the box (left of it on
  screens under about 1,700px). On screens 1,400px and wider the middle column shifts right 1.5em.
- **Chapters:** Part I Macroeconomics (1-6), Part II Financial Markets (7-11), Part III Applications (12 Prediction
  Markets, 13 Cryptocurrencies, 14 Insurance, 15 Foreign Exchange; Colin renamed it from New Topics Dec 23, 2026, since these chapters apply
  Parts I and II; 13-15 are "coming soon" placeholders for now; a 2008 financial crisis chapter may come later). Written so far: 1 Money and Markets (finished Dec 21, 2026; Colin wants exactly two
  numbered sections, Origins of Money (only subsection: Functions of Money) and Three Key Markets, and more early currencies than his notes have), 2 Classical Economics,
  3 Keynesian Economics (first draft finished Dec 21, 2026, reviewed by Colin; its figures are in
  `_figures/money-and-banking/keynesian-economics-chapter/`, built into `images/money-and-banking/keynesian-economics/`)), 4 Money and the Federal Reserve (slug `money-and-the-federal-reserve`; first draft Dec 22, 2026, reviewed by Colin; combines notes sections 5 and 6
  in a new order Colin chose: Value of the Financial System, How Banks Create Money, What Is Money, Federal Reserve (subsection
  Dual Mandate); keep most of the Value of the Financial System list; never mention the Phillips curve; figures in
  `_figures/money-and-banking/money-and-the-federal-reserve-chapter/`), 5 Monetary Policy (first draft finished Dec 22, 2026, reviewed by Colin; follows the plan under Yearly updates; reuses Chapter 3's
  AD graphs, Chapter 1's loanable funds supply-increase graph and Chapter 4's `ch-rates.svg`; no figures of its own yet), 6 Federal Funds Market (first draft finished Dec 22, 2026, reviewed by Colin, who may revise it later; follows notes section 9 in order: Setup,
  Surplus and Shortage (which also covers concurrent shifts; Colin didn't want its own section), Increasing and Decreasing the Money Supply (graphs only, the words are in Chapter 5),
  Federal Funds Rate Drives All Rates; figures in `_figures/money-and-banking/federal-funds-market-chapter/`), 7 Time Value of Money (first draft finished Dec 21, 2026, approved by Colin as is; sections Future Value, Present Value,
  Fisher Equation (subsection Inflation and Interest Rates), Risk; figures in `_figures/money-and-banking/time-value-of-money-chapter/`), 8 Bonds (first draft Dec 22, 2026; reviewed by Colin; sections
  Characteristics, Types (one subsection per bond type), Bond Market (subsections Supply Shifters and Demand Shifters); the notes'
  Bond Market Practice is left out since it is in the practice problems; the Bond Market section shows the loanable funds and goods
  market versions side by side, with a translation table, then uses the goods version; "discount rate" for bonds is the prevailing
  interest rate, flagged in the text as different from the Fed's discount rate; figures from `_figures/money-and-banking/bonds-chapter/make.py`, except `ch-coupon-price.tikz` (coupon bond price over time), written by hand; Consol shows a table of present values approaching the limit before the formula), 9 Yield Curve (first draft Dec 23, 2026, reviewed by Colin; from notes section 12; sections
  Interest Rate Drivers, Expectations Hypothesis, Term-Structure Premiums, Yield Curve (subsections Yield Curve and Expectations,
  Yield Curve as an Economic Indicator), Quantitative Easing; notation $$i_{n,t}$$, $$i_{1,t+1}$$ (future-proof, no years; the practice
  problems still use 2100, 2101...); Colin's track record numbers stay: last 8 recessions preceded by an inversion, 3 false positives
  (2022 to 2024 is one); 2020 (COVID) is the correlation-not-causation example; no random-dates probability (Colin says his 3% is
  inflated), but keep the point that the link could be chance that gained power once people believed it; bank runs/SVB/FDIC left out;
  graphs from `_figures/money-and-banking/yield-curve-chapter/make.py`; the spread chart is interactive with recession shading), 10 Stocks (first draft Dec 23, 2026, not yet reviewed by Colin; from notes section 13;
  an untitled opening on what a stock is (residual claimants, limited liability, IPO, debt vs equity financing), then sections
  Stock Market Indexes (subsections Price-Weighted, Value-Weighted), Value of Stocks, Dividend Discount Model, Stocks and Risk;
  i* is the risk-free rate; Stocks and Risk says every earlier price assumed risk neutrality, so it is the most anyone would pay,
  and reuses the Dividend Discount Model example with a risk premium; index example uses hypothetical Companies A and B; reviewed by Colin;
  Dow footnote cites John Prestbo (CBS News, NPR Planet Money) since no Dow or Jones quote exists), 11 Active vs Passive Investing (first draft Dec 23, 2026,
  not yet reviewed by Colin; from notes section 14; an untitled part on active vs passive investing, then sections Why Active Investors Struggle (ends with arrogance and diversification paragraphs),
  Efficient Market Hypothesis; intro links chapters 5-7 of Brent Evans's freefinancebook.com, which much of it is based on; SPIVA footnote;
  figures from `_figures/money-and-banking/active-vs-passive-investing-chapter/make.py`), and
  12 Prediction Markets; the rest say "coming soon" but already
  show their practice problems.
- **Figures:** `cd _figures/money-and-banking/<folder> && sh ../../build.sh ../../../images/money-and-banking/<chapter>`.
  Figures use `scale=0.01` with coordinates in the hundreds; keep every coordinate under about 575 or TeX overflows
  (use `scale=0.02` and halve the numbers if more room is needed). In the page:
  `<figure><img src="/images/money-and-banking/<chapter>/<name>.svg" alt="..."></figure>` (`class="keyed"` for a graph with a key beside it, sized so its text matches the 440px market graphs;
  `class="wide"` for full text width, `class="map"` for wider
  figures).
- **Interactive charts:** `assets/js/time-chart.js` draws a line chart with 2/5/10/25-year/All buttons and a slider
  (`<div class="time-chart" data-src="...json" data-label="..." data-divide="1000" data-prefix="$">` with a static
  `<figure>` fallback inside, then `<script src="/assets/js/time-chart.js"></script>`). Styles in `_sass/_book.scss`.
  An optional second series (`data-src2`, `data-label2`, `data-suffix2`, `data-name`/`data-name2`) adds toggle buttons.
  `data-shade` (JSON list of ["YYYY-MM", "YYYY-MM"]) draws gray recession bands; `data-period="month"` labels the slider by month.
  Used for the 10-year minus 3-month spread in Yield Curve (`spread.json`, `recessions.json` in `images/money-and-banking/yield-curve/`).
  Used for RGDP in Classical Economics: level (`rgdp.json`) and quarterly growth rate, annualized (`rgdp-growth.json`, FRED
  A191RL1Q225SBEA), both in `images/money-and-banking/classical-economics/` from `_tools/fred_graphs.py`. RGDP is only quarterly.
- **Numbered lists** in chapter text sit flush with the paragraphs (no indent, `list-style-position: inside`) with paragraph
  spacing between items and no extra space above the list (`_sass/_book.scss`, approved Dec 23, 2026). Practice problem parts and footnotes keep their own layout.
  Write them as `1. **Label.** text`, never `**1. Label.**`.
- **Small tables:** add `{: .narrow}` on the line right after a two-column table with short entries, so it is only as wide as its contents and centered.
- **Font rendering:** the theme puts the left sidebar on its own layer (`transform: translate3d`), which makes its
  text look thinner on Windows. The "On This Page" box and hover panel get the same transform so both sidebars look
  identical. Both use 0.85rem.
- **Teaching page** (`_pages/teaching.html`): Money and Banking shows Syllabus | Materials | Textbook.

## How the rest of the site works

- **Theme:** AcademicPages (a fork of Minimal Mistakes) on Jekyll, built and hosted by GitHub Pages from `master`.
  Custom domain in `CNAME` (`colinpadams.com`). Site settings, the author sidebar (photo, bio, links), plugins and
  per-folder defaults are in `_config.yml`.
- **Header menu:** `_data/navigation.yml` → `main` (Research, Teaching, Curriculum Vitae, Contact; Posts is commented
  out). "Home" is the site title.
- **Main pages** are written by hand in `_pages/` (mostly HTML inside Markdown files). Edit them directly:

| Page | File | Notes |
|---|---|---|
| Home `/` | `_pages/home.md` | Custom full-width layout with its own `<style>` block; photo `images/8-5-26 (No Button).png`; social links |
| Research `/research/` | `_pages/research.html` | Fields, working papers, published papers, RA work, presentations by year. Abstracts use `<details class="abstract-toggle">` (styled in the page). Paper PDFs in `papers/` |
| Teaching `/teaching/` | `_pages/teaching.html` | GCSU courses (Personal Finance, Money and Banking) and FSU courses, each with Syllabus / Materials / other links; student comments. Files in `teaching/` (`syllabi/`, `evaluations/`, course PDFs) |
| Personal Finance Resources | `_pages/personal-finance-resources.html` | Linked from Teaching ("Resources") |
| Curriculum Vitae `/cv/` | `_pages/cv.md` | HTML CV plus link to `CV.pdf` at the repo root (also the sidebar CV link) |
| Contact `/contact/` | `_pages/contact.html` | Email, phone, office, student hours, mail address |
| Money and Banking `/money-and-banking/` | `_pages/money-and-banking/` | The textbook (sections above) |

- **Blog posts:** `_posts/` (7 posts, 2025), images in `images/post images/`. The Posts page (`_pages/posts.html`)
  exists but is not in the header menu.
- **Template leftovers:** `_publications/`, `_talks/`, `_teaching/`, `_portfolio/`, `_drafts/`, `talkmap*`,
  `markdown_generator/`, and sample pages like `_pages/markdown.md` and `non-menu-page.md` came with the theme and
  are not used by the real pages. Leave them unless Colin asks.
- **Look and scripts:**
  - Theme styles: `_sass/` (colors in `_variables.scss`, primary color `#3B6064`), compiled by `assets/css/main.scss`.
  - Site-wide font and spacing overrides: `assets/css/custom.scss` (served as `custom.css`, loaded in
    `_includes/head.html`).
  - `_includes/head/custom.html` loads favicons, MathJax 3 (for `$$` math), GoatCounter and Google Analytics.
  - Layouts: `_layouts/default.html` (page shell and the copyright footer), `single.html`, `archive.html` (most
    main pages), `book.html` (textbook).
- **Other folders:** `images/` (photos, favicons, textbook figures), `webpages/` (PDF copies of GCSU web pages),
  `assets/` (CSS, JS, fonts).

## How to work

- **Preview locally:** `bundle exec jekyll build --config _config.yml,_tools/local_preview.yml -d /tmp/site`, serve
  `/tmp/site` on port 4000, and screenshot with Playwright at 1920, 1280 and 390 px wide. The local config points
  `url` at localhost so the preview uses local CSS.
- **Push:** `git -c push.negotiate=true push origin HEAD:master HEAD:money-and-banking-book`. GitHub Pages rebuilds in
  about a minute; check the live page.
- **Gotchas:**
  - GitHub Pages compresses HTML onto one line, so `//` comments break inline JavaScript. Use `/* */`.
  - The theme sets `.nav__list a { color: #FFF !important }`; book styles override it with `.sidebar .nav__list a`.
  - The sticky element in the right sidebar must be the `details` box, not the `.toc` inside it.
  - Liquid treats `{{` and `{%` in Markdown as code; avoid them in content.

## Yearly updates

- **Keynesian Economics, Debt section:** Colin keeps the budget table (narrow) and the full-width deficit line graph (`ch-deficits.tikz`, data from FRED series FYFSD) and updates both each year. Final numbers come out in
  early November in CBO's "Monthly Budget Review: Summary for Fiscal Year". "Other" is total spending minus the
  listed categories. Update the table, add the new year to the graph, update footnote 2 and its link, and
  "As of 2027, the last surplus was in 2001". Military is DoD only.

- **FRED graphs:** `python3 _tools/fred_graphs.py` downloads FRED data and rewrites Classical Economics' `rgdp.tikz`
  (update its footnote 1) and
  `ch-money-supply.tikz` (M1, M2) and `ch-rates.tikz` (unemployment, CPI inflation, 30-year mortgage); then rebuild the figures
  and update the "as of" month in footnote 2 and the M1/M2 totals in the text. `ch-rates.svg` (built into the same images folder) is
  for the Monetary Policy chapter, where Colin wants it (with a FRED source footnote); it is not used in Chapter 4.
  It also writes Yield Curve's `spread.json`, `recessions.json` and static fallback `ch-spread.tikz` (T10Y3MM from 1982, GS10 minus
  TB3MS before; USREC); rebuild that folder and update footnote 1's month. Update "As of 2027, no recession has followed" (2022 inversion).

- **Monetary Policy chapter plan (agreed Dec 22, 2026):** combines notes sections 7 and 8. Sections: Goal of Monetary Policy
  (same goal as counter-cyclical fiscal policy, refer to Chapter 3; AD graphs for increasing and decreasing the money supply;
  the rates graph `ch-rates.svg`); Fed's Tools (the Fed decides, the Treasury prints; what each of the five tools is, no
  directions); Increasing the Money Supply and Decreasing the Money Supply (the tools that work in that direction, each step by
  step, ending with why the remaining tool doesn't work; the summary table ends Decreasing); Monetary vs Fiscal Policy (the five criticisms from
  Chapter 3 in order). Say "full employment", never "inflationary gap" (Keynesian view). Keep the federal funds rate short;
  ceiling, floor and targeting go in Federal Funds Market.

## Still to do

- Three Keynesian problem graphs (a6c, a7d, a8d) were corrected on the website Dec 21, 2026 so CPI' sits where AD' crosses AS.
  Colin was given the LaTeX; until it is in Overleaf, rerunning `convert_problems.py` brings the error back.
- Keynesian problems 3(c), 3(d) and 4(d) (Keynesian multiplier) were added on the website Dec 21, 2026. Colin was given the LaTeX;
  until it is in Overleaf, rerunning `convert_problems.py` drops them.
- Time Value of Money problem graphs 9(a) and 10(a) were swapped on the website (Dec 21, 2026) to match the PDF; the TikZ files
  had them backwards. Check the LaTeX master; if it has them backwards too, rerunning `convert_problems.py` swaps them back.
- Write the remaining chapters (one at a time, from the lecture notes, following the rules above).
- Possibly shorten Prediction Markets further (Polymarket dispute steps, legal background, hedging math).
- Solve the heading + bold key term duplication.
- Early 2027: recheck the sports betting map (Wisconsin online betting not yet live; Nebraska pushing online betting).
- Colin may send the lecture notes `.tex` so figures can match his originals exactly.
