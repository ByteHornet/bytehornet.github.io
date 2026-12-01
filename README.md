# Personal website

Static site for GitHub Pages. Mobile-first CSS, one small script (the menu), self-hosted fonts.

## Publish
`index.html` and the other pages are in the repository root, ready to serve.

1. Create a public repository named `<username>.github.io`.
2. From the folder containing `index.html`:

        git init -b main
        git add -A
        git commit -m "Personal website"
        git remote add origin https://github.com/<username>/<username>.github.io.git
        git push -u origin main

3. Settings → Pages → Source: **Deploy from a branch**, `main`, `/ (root)`.

## Change the site
Edit files in `source/`, rebuild, then commit and push. Do not edit the root HTML by hand;
rebuilding overwrites it.

    pip install -r source/requirements.txt
    python source/build.py
    python -m http.server      # preview

Photos go in `source/images/` (see its README), followed by a rebuild.

## Edit
| What | Where |
|---|---|
| Name, email, LinkedIn, draft flag | `content/site.yml` |
| Roles, company names, responsibilities | `content/career.yml` |
| Research notes | `content/research/` (copy `_template.md`) |
| Page copy | `templates/` |
| Design | `static/style.css` |

Milestones (`templates/career.html`), the home record strip (`templates/home.html`)
and the biography (`templates/profile.html`) repeat some dates and company names.
Update them together with `career.yml`.

## Still to confirm
- [ ] Spelling: V Digita Pvt. Ltd., Benk, Unidef
- [ ] Whether the March 2012 Bitcoin purchase can be documented
- [ ] Wording about approach on the Profile and Markets pages
- [ ] Name of the new trading company, when you want it shown
- [ ] Responsibilities and achievements per role (`notes` in `career.yml`)

## Identity and direction
Three areas: independent market involvement, technology and financial systems,
fintech architecture, strategy and operations. They are shown side by side,
without claiming that one produced results in another.

- **A, The Ledger (chosen):** warm ivory, ink, oxblood; editorial serif; dated records. Suits a long factual history and written research, and reads well on a phone.
- **B, Research Desk:** graphite and steel blue; sans-serif. Sharper, but leans on a headline claim and needs a steady flow of notes.
- **C, Three Disciplines:** off-white and deep teal; large type and a diagram. Memorable, but overlapping circles imply a connection the facts do not establish.

## Architecture
Home · Profile · Career (employment and milestones) · Markets · Research (index and article) · Technology · Contact · 404

## Design system
- Type: Gelasio (headings, long reading), DM Sans (interface, body). Licences in `static/fonts/`.
- Colour: paper `#F5F1E8`, sheet `#FBF9F4`, ink `#18202D`, navy `#1E3353`, muted `#565C66`, rule `#D5CDBD`, accent `#7C2D2A`.
- Spacing: 8, 16, 24, 40, 64 px. Gutter 20 px, 40 px from 768 px.
- Grid: one column; label and content columns from 768 px; maximum width 70rem.
- Breakpoints: 576 (buttons in a row), 768 (columns), 960 px (full navigation).
- Navigation: menu button below 960 px; links remain visible without JavaScript.
- Buttons: solid ink (primary), outlined (secondary), at least 48 px high on phones.
- Content: ruled rows rather than boxed cards. Double rule opens a record.
- Career timeline: date beside role from 768 px. Milestones: solid navy line for career, dashed oxblood for personal, always labelled.
- Articles: category, date, title, summary, serif body, disclaimer.
- Home: dark opening, oxblood markets band, career list generated from `career.yml`.
- Motion: only a short button colour change; off with reduced-motion.
