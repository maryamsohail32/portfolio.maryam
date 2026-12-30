# Maryam Sohail Ahmed — Portfolio

Personal portfolio website for **Maryam Sohail Ahmed**, an AI engineer building production-minded systems.

**Live site:** https://maryamsohailahmed.vercel.app

## What is in this repository

| Path | Purpose |
| --- | --- |
| `index.html` | The complete single-page portfolio (markup, styles, and scripts). |
| `assets/` | Images used by the page, including project screenshots, portrait photos, and the Open Graph sharing image. |
| `docs/` | Maintenance notes for updating content and deploying the site. |
| `scripts/` | Helper scripts for maintaining the site content. |
| `Maryam Sohail Ahmed - CV.pdf` | Downloadable CV linked from the portfolio. |

## Run locally

No build step is required. Serve the folder with any static file server, for example:

```bash
python -m http.server 8000
```

Then open http://localhost:8000 in a browser. Serving over HTTP (rather than opening the file directly) matches how the deployed site resolves the `assets/` paths.

## Updating the site

1. Edit `index.html` for copy, project, and experience changes.
2. Add or replace images under `assets/` and keep the referenced file names in sync.
3. Check the page at a mobile width as well as on desktop before pushing.
4. Verify the meta description and Open Graph tags in the `<head>` still match the current role and live URL.

## Contact

- GitHub: https://github.com/maryamsohail32
- LinkedIn: https://www.linkedin.com/in/maryam-sohail-ahmed
- Email: maryamsohailahmed02@gmail.com

## Documentation

The maintenance guides live in [`docs/`](docs/README.md): start with the [docs index](docs/README.md) for the content update checklist, deployment notes, accessibility checklist, and the chatbot adversarial test report.
