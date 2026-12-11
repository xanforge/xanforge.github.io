# XanForge Portfolio — Godbless Niboro

Static portfolio site for **Godbless Niboro (XanForge)**: Python automation,
Telegram lead & alert bots, API monitoring, spreadsheet workflow automation,
and WhatsApp-enquiry websites.

Live site: <https://xanforge.github.io/>

## Featured work

1. [telegram-lead-alert-bot](https://github.com/xanforge/telegram-lead-alert-bot) — lead intake, validation, de-duplication, urgent-lead alerts, logging, daily summary. CI green; packaged as a single-file executable.
2. [telegram-api-monitor](https://github.com/xanforge/telegram-api-monitor) — API endpoint monitoring with Telegram alerts.
3. [client-workflow-automation](https://github.com/xanforge/client-workflow-automation) — data, API, SQLite, reporting, and Telegram workflow system.
4. [file-automation-tool](https://github.com/xanforge/file-automation-tool) — Python CLI for organising files and detecting duplicates.
5. [pentest-lab](https://github.com/xanforge/pentest-lab) — defensive, lab-based security learning.
6. [autorevive-ng](https://github.com/xanforge/autorevive-ng) — demo/template service-business site pattern (not a live client deployment).

No invented clients, testimonials, or qualifications are claimed on this site.

## Pricing shown on the site

- Pilot build: **$150–$250** for the first two pilot clients, target live within 7 days for a scoped pilot.
- Telegram bot standard tiers: **$250 / $450 / $750**.
- Spreadsheet automation or WhatsApp-enquiry website: **$200–$500**.
- Terms: **50% deposit** to start, balance on delivery.

## Contact

- Email: xandamaestro@gmail.com
- Phone / WhatsApp: +234 703 795 0212
- GitHub: <https://github.com/xanforge>
- LinkedIn: <https://www.linkedin.com/in/godbless-niboro-985562436>

## Structure

| File | Purpose |
| --- | --- |
| `index.html` | Single-page portfolio (semantic, accessible, Open Graph / Twitter meta, JSON-LD) |
| `style.css` | Responsive styling, visible focus states, reduced-motion support |
| `script.js` | Progressive enhancement only (footer year); page works without JS |
| `404.html` | Not-found page |
| `robots.txt`, `sitemap.xml` | Crawler hints |
| `scripts/check_links.py` | Local/CI validation: local files, in-page anchors, link syntax |
| `.github/workflows/pages.yml` | GitHub Pages deployment |
| `.github/workflows/ci.yml` | Link/HTML validation on push and pull requests |

## Validate locally

```bash
python3 scripts/check_links.py
# Optional, also checks external URLs over the network:
python3 scripts/check_links.py --online
```

## Deploy

Pushing to `main` triggers the GitHub Pages workflow, which uploads this
repository root as the Pages artifact. No build step is required.
