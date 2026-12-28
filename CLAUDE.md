# Guide for Claude: colinpadams.com (Colin Adams)

Colin's academic website (GitHub Pages, AcademicPages / Minimal Mistakes theme), live at https://colinpadams.com.
This file is excluded from the site build (`_config.yml` → `exclude`).

**The Money and Banking textbook is hidden here, not deleted.** On Dec 28, 2026 it moved to its own site, Applied Money and Banking
(https://appliedmoneyandbanking.github.io, repo `appliedmoneyandbanking/appliedmoneyandbanking.github.io`). **Edit the book there, not here.**
Colin wants the old files kept in this repository but not reachable at any URL, so `_config.yml` → `exclude` lists `_pages/money-and-banking`,
`images/money-and-banking` and `assets/js/time-chart.js`. Don't remove those lines, and don't mention or link the book on this site, unless he
asks. The rest of the book's code is still in place (`_includes/money-and-banking/`, `_layouts/book.html`, `_sass/_book.scss`,
`_data/navigation.yml`, `_figures/`, `_tools/`). The old guide to it is this file at commit `4cc3144`. `teaching/MoneyBanking.pdf`
(practice problems) stays public: the Teaching page and the book both link to it.

## Colin's rules (always follow)

0. **Keep this file up to date.** Whenever a significant change is made (a new rule or preference from Colin, a change to how the site is built, a new tool or gotcha), update this file in the same commit.
1. **Writing style:** no em dashes anywhere. Concise, direct, confident. No filler, no redundancy between sections.
2. **Show before changing the look.** For any visual or layout change, build locally and send preview screenshots
   (before and after) first, then publish once Colin says yes. Number your options and thoughts.
3. **Phones must not change** unless Colin asks. The mobile layout is approved as is.
4. **Keep few font styles and sizes.**
5. **Accessibility may never change how the page looks.** Alt text, ARIA labels and hidden screen reader text are
   fine; anything visible is not (e.g., the footer's #777 gray was left as is). Every figure needs descriptive alt
   text.
6. **Colin trusts Claude to commit and push website changes** once he has approved them. Push to `master` (live); verify on the live site afterward.

## How the site works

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

- **Link colors:** every link uses the site's teal (`$link-color: $primary-color` in `_sass/_variables.scss`), visited or not.
- **Teaching page:** Money and Banking shows Syllabus | Materials.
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
    main pages).
- **Other folders:** `images/` (photos, favicons), `webpages/` (PDF copies of GCSU web pages),
  `assets/` (CSS, JS, fonts).

## How to work

- **Preview locally:** build with `bundle exec jekyll build` and an extra config that sets `url: "http://localhost:4000"` (so the preview uses
  local CSS), serve it on port 4000, and screenshot at 1920, 1280 and 390 px wide.
- **Push:** `git -c push.negotiate=true push origin HEAD:master`. GitHub Pages rebuilds in
  about a minute; check the live page.
- **Gotchas:**
  - GitHub Pages compresses HTML onto one line, so `//` comments break inline JavaScript. Use `/* */`.
  - Liquid treats `{{` and `{%` in Markdown as code; avoid them in content.
