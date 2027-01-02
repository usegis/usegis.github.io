# Publishing usegis.org

A push to `main` publishes the site, so `main` is always what's live. A change usually shows up within a minute or two, though a
browser can keep an old copy for up to 10 minutes.

## What's where

| On the site | File |
|---|---|
| Home page | `index.html` |
| [/tools/](https://usegis.org/tools/) | `pages/index.md` |
| /tools/street-index and the other tools pages | `pages/street-index.md`, and so on |
| [/reports/](https://usegis.org/reports/) | `pages/reports.md` |
| The reports | The PDFs in `reports/` |
| [/about](https://usegis.org/about) | `pages/about.md` |
| [/privacy](https://usegis.org/privacy) | `privacy.html` |

The county pages at [/data/](https://usegis.org/data/) come from the [usegis/data](https://github.com/usegis/data) repo.

## Change a page

1. Edit the Markdown file in `pages/`.
2. See it locally. Run `npm ci` once first:

   ```bash
   cd ~/workspace/usegis.github.io && npm run build
   ```

   ```bash
   cd ~/workspace/usegis.github.io && python3 -m http.server 8000 -d _site
   ```

   Then open `http://localhost:8000/tools/street-index.html`. Local addresses need the `.html`. Press Control-C to stop.
3. Commit it:

   ```bash
   cd ~/workspace/usegis.github.io && git commit -am "Street index: what changed"
   ```

4. Publish it, as below.

## Add or replace a report

Reports arrive here as finished PDFs. Nothing in this repo makes them.

1. Put the PDF in `reports/`. To replace one, keep the same file name, so every link already sent opens the new version.
2. In `pages/reports.md`, change the report's date to match the PDF. A new report needs a paragraph with its link, its date
   and what it covers.
3. Open the PDF and read it. Anyone can download it once it's pushed.
4. Commit the PDF and the page together:

   ```bash
   cd ~/workspace/usegis.github.io && git add reports pages/reports.md && git commit -m "Reports: what changed"
   ```

## Publish

See what's about to go live:

```bash
cd ~/workspace/usegis.github.io && git fetch && git status -sb && git log --oneline origin/main..main
```

Then push:

```bash
cd ~/workspace/usegis.github.io && git push origin main
```

Watch the Deploy to GitHub Pages run until it finishes:

```bash
cd ~/workspace/usegis.github.io && gh run watch
```

To check that the live PDF is the one you just pushed (no output means they match):

```bash
cd ~/workspace/usegis.github.io && curl -s https://usegis.org/reports/street-index-bill.pdf | cmp - reports/street-index-bill.pdf
```

## If something goes wrong

- **The push is refused:** someone else's change is on GitHub. Run `git pull --rebase`, then push again.
- **The run fails:** the old site stays up. Open the run on GitHub to see which step failed, fix it, and push again.
- **The wrong thing went live:** undo it with a new commit, then push. Put the commit's own ID in place of `COMMIT`:

  ```bash
  cd ~/workspace/usegis.github.io && git revert COMMIT
  ```
