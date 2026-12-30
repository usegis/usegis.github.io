# usegis.github.io - working notes

The UseGIS home page at https://usegis.org/: the logo over two cards, the precinct lookup at
https://lookup.usegis.org/ (its own repo, `usegis/precinct-lookup`) and the `precinct-lookup` npm package. This repo is public, so these notes cover only
the site itself.

## Files

- `index.html`: the logo, then a card for each project (title and a line of copy
  beside an image; stacked on a phone), then the footer. Plain HTML and CSS, no build step.
- The footer, "© 2026 UseGIS | about | data | tools | privacy", is written out in `index.html`, `privacy.html`,
  `pages/template.html`, `usegis/convert` (`public/index.html`) and `usegis/data` (`docs/_layouts/default.html`), so
  change all five together. The page you're on is bold, not a link (`bin/build.mjs` does that for the template), and
  every /data page shows "data" that way (2026-12-29).
- `lookup.svg`: the lookup card's image, drawn by `bin/lookup_svg.py` (`python3 bin/lookup_svg.py > lookup.svg`):
  a P-shaped precinct (P for precinct, from Woodie's sketch: two blocks wide and three deep, every corner on an intersection, the bowl closed by a diagonal across one block) on city blocks in one-point perspective
  (Woodie's concept, 2026-12-05, replacing the two-point view of 2026-11-21): streets running away meet straight above the P's middle street, and the frame is
  centered on the P, not on that street (Woodie: the P should look centered); cross streets stay level, and streets widen toward the viewer. A low view: base blocks twice as wide as tall, rows shrinking fast going up.
  The outline runs down street centerlines. Every block is clipped to the square frame, so nothing is drawn outside the view (Woodie: no clipped extras). Perspective, not isometric, keeps it apart
  from ArcGIS's look. `bin/favicon_ico.py` draws the lookup's `public/favicon.ico` (48, 32 and 16 px) from this file's
  precinct alone (`python3 bin/favicon_ico.py lookup.svg ../precinct-lookup/public/favicon.ico`, needs Pillow). A precise print version from real streets is planned. The npm card shows `npm install precinct-lookup` and `npx precinct-lookup fetch 41` instead of an image (2026-11-21).
- `grid.svg`: the faint background grid, a flat drawing of a floor fading toward a horizon near the top, pinned
  behind the page. It's a still image on purpose: a 3D CSS grid (2026-11-21) made card hovers glitch.
- `linkedin/banner.png`: the UseGIS LinkedIn cover (1128x191 at 2x), the grid's blue floor fading to a horizon at
  the top, drawn by `bin/banner_png.py` (`python3 bin/banner_png.py linkedin/banner.png`, needs Pillow) (2026-11-22). `x/header.png`: the same floor for X's 1500x500 header
  (`python3 bin/banner_png.py x/header.png 1500 500`); the account is @UseGISorg, since @usegis belongs to UseGIS
  Limited in Exeter, England. `linkedin/logo.png`: the bug (the logo's three sheets, no wordmark) at 400x400 on white, cropped close (Woodie, 2026-11-22),
  drawn from `usegis.svg` by `bin/logo_png.py`.
- `pages/` (2026-11-23): reference pages for county Elections and GIS staff, under usegis.org/tools/ (Woodie, 2026-11-24: `tools`,
  not `data`). `index.md` is /tools/ ("Lookup tools"); `precincts.md` ("Precinct shapefiles"),
  `addresses.md` ("Address data"), `districts.md` ("District lists") and `ranges.md` ("Street ranges", the file format)
  are /tools/precincts and so on. `attributed.md` ("Attributed list", renamed from "Attributed addresses" 2026-12-25; merged 2026-12-18 with the old
  extract/street guide page, whose addresses forward here) is the one ask: site addresses with their precincts, from
  Elections (the election system's street guide) or from GIS (a precinct column on the address layer). It says what a
  lookup uses, never what it doesn't. Its table compares ten counties before and after their lists; the text names none of them. Choosing them (Woodie, 2026-12-21): always the largest and smallest county that sent a list (San Francisco, Inyo), then the biggest gains across a range of sizes, and some that stop short of 100% (Mendocino, Colusa), to show what a list can do without singling out any county's data. The columns are County, Before and After.
  Woodie rewrote the intro the same day: it says "this list", never "the county's own data", since a county has so much
  data. Not used yet: attributed addresses from a few counties help every county, because they show where a lookup goes
  wrong, and many of those fixes also help where only address points are available. `updates.md` ("Keeping it current", 2026-11-29) holds how each source stays current and which counties use each, linked from the /tools/ index (the attributed page dropped its link 2026-12-19). Written in plain Markdown so anyone can edit them. Conventions: `## 1. Live layer` is a
  numbered level with the anchor `#live-layer`, so an email can say "today you have this, we hope you'll consider
  that"; each level has **Method:** and **Result:**, then a paragraph starting `Publisher: `, the small line naming the office that publishes the data (label shown; the older `Who: `/`Source: ` drop it) (Woodie, 2026-11-26); a last line `[Back](./)` returns to
  the /tools/ index (`See also: ` still works for other pages); other `##` headings are notes. `bin/build.mjs` (markdown-it) renders them through
  `pages/template.html` (root-relative paths) and leaves a redirect at each old address (/precincts first, then /data/precincts), keeping any `#level`. Nothing county-specific here (Woodie: specifics go in the GitHub docs).
  Linked as "tools" in the home page footer (2026-11-24).
- `pages/about.md` (2026-11-28): /about, not under /tools/ (`bin/build.mjs` special-cases it), for a board of
  supervisors or anyone checking who's behind UseGIS: why (political noise, yet no easy way to find your own
  precinct) and what it does. No bio since 2026-11-28. Never johnwoodell.org (a campaign site) or vendor names like PDI. Linked as "about" in the home page and page footers.
- `reports/` (2026-12-13): finished PDFs at usegis.org/reports/, built in the private ca-lookup repo (its
  `bin/report.py`) and copied here; nothing generates them in this repo. `pages/reports.md` is the index at /reports/
  (`bin/build.mjs` special-cases it): one paragraph per report with its link, published date, what it holds and who it's
  for. File names carry no date, so a regenerated report keeps its address; update the date on the index with it.
  First: `public-gis-data.pdf`, "Public GIS data from California counties". Not linked from the footers yet.
- `privacy.html`: no cookies or analytics; GitHub Pages may log requests. It covers this site only (Woodie,
  2026-11-21: keep focus on the site, not other sites).
- `usegis.svg`: Woodie's logo (layered map sheets over "UseGIS"). Since 2026-11-21 the sheets are open outlines,
  each line stopping where the sheet above covers it, so one file works on light and dark pages.
- `favicon.ico`: Woodie's 32x32 layered sheets. `apple-touch-icon.png`: the bug at 180x180 for phone home screens and
  Chrome's shortcut tiles (`python3 bin/logo_png.py usegis.svg apple-touch-icon.png 180`) (2026-11-25).
- `CNAME`: `usegis.org`.

## Publishing

GitHub Pages through `.github/workflows/pages.yml` (2026-11-23): on a push to `main` it runs `npm ci` and `npm run build`,
which copies the static files and renders `pages/*.md` into `_site/` (gitignored), then deploys that in its own job.
Custom domain usegis.org, HTTPS enforced. Live within a minute or two; GitHub caches pages for up to 10 minutes. Woodie
pushes, or says yes first. No local preview needed for the Markdown pages.

DNS at Network Solutions: A `@` 185.199.108.153, .109, .110 and .111; CNAME `www` usegis.github.io (GitHub redirects
www to usegis.org); CNAME `lookup` usegis.github.io for the lookup's repo. usegis.org is verified for Pages in the
`usegis` org.

## The ask

The ask is current precinct shapes and a way to match each address to a precinct (a street guide best), so anyone can
build on them. District lists stay out of it (Woodie, 2026-11-29): the districts page is for a county running its own
lookup, never something we ask a county to publish.

## Copy

Fewest words that stay accurate; follow Woodie's wording. The page stays about UseGIS: links only to its own projects (the
lookup and the npm package).

Pages state facts that explain each piece of the puzzle: "A precinct lookup uses...", "A precinct map is a set of
shapes...", not "we" or "I" (Woodie, 2026-12-19). Use "we" or "our" only when UseGIS itself needs, wants or does something,
as on `attributed` ("Our precinct lookup uses..."), `about` and the home page, where avoiding it would be more confusing.

Images are our own drawings, like `lookup.svg`. Reference artwork for them is kept privately, never in this repo
(Woodie, 2026-12-13).
