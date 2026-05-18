# program-benchmaxxing Site

This folder contains the GitHub Pages site for the research project.

## Local Development

Open `index.html` directly in a browser, or serve it:

```bash
python -m http.server 8000 --directory site
```

## Two-Way Q&A Sync

- All Q&A lives in `qa.json`
- The site loads questions dynamically from this file
- When new valuable exchanges happen in research sessions, update `qa.json` and commit
- New questions suggested from the site are currently captured as notes (future: auto-create GitHub issue)

## Deployment

GitHub Pages can be pointed to the `site/` folder (Settings → Pages → Source: Deploy from branch → `site` folder).