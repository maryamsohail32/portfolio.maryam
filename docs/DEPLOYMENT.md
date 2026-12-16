# Deployment

The portfolio is a static site: `index.html` plus the files in `assets/`. There is no build step and no server-side code.

**Live URL:** https://portfolio-maryam-iota.vercel.app

## How a change reaches the live site

1. Commit the change to the `main` branch of this repository.
2. The hosting project picks up the new commit and publishes the updated static files.
3. Open the live URL and confirm the change is visible. If an old version appears, hard-refresh before assuming the deploy failed, because browsers cache static assets aggressively.

## Pre-deploy checks

- Serve the folder locally first (`python -m http.server 8000`) and check the page loads with no missing images.
- Keep file names in `assets/` lower-case and hyphenated; URLs are case-sensitive on the host even when they work on a local filesystem.
- Keep the canonical and Open Graph URLs in `index.html` pointing at the live URL above.
- Do not commit secrets. This site needs no API keys, tokens, or environment variables.

## If the live site looks stale

1. Confirm the commit is on `main` in this repository.
2. Confirm the deployment for that commit finished successfully in the hosting dashboard.
3. Hard-refresh the live page, then check it in a private window to rule out local caching.
