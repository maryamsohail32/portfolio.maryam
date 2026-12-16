# Content update checklist

Use this checklist whenever portfolio content changes, so the page, its metadata, and the downloadable CV stay consistent with each other.

## Before editing

- [ ] Confirm the new fact (role, project, metric, or date) from its source before publishing it.
- [ ] Decide which sections are affected: hero, about, projects, experience, education, or contact.
- [ ] Prepare any new image under `assets/` with a descriptive, lower-case file name.

## While editing `index.html`

- [ ] Update the visible copy and any matching `aria-label` or `alt` text.
- [ ] Keep project links pointing at the live demo or repository they describe.
- [ ] If the headline role changes, update `<title>`, the meta description, and the Open Graph / Twitter tags together.
- [ ] If the sharing image changes, replace `assets/og-image.png` and re-check `og:image` and `twitter:image`.
- [ ] If the CV changes, replace the file in `assets/` and confirm every CV link still resolves.

## Before pushing

- [ ] Serve the folder locally (`python -m http.server 8000`) and click through every section.
- [ ] Check the layout at a mobile width and on desktop.
- [ ] Confirm no image returns 404 and no section is left with placeholder text.
- [ ] After deployment, open the live site and verify the change is visible there, not only locally.
