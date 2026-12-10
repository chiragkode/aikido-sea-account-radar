# Aikido SEA Account Radar

A working territory tool for Aikido Security's Southeast Asia sales team. It ranks 66 engineering-led companies across Singapore, Indonesia, Malaysia, the Philippines, Thailand and Vietnam by **fit** and **timing** for Aikido, then tells the AE the entry wedge, who they are displacing, the compliance driver and which Aikido customer to use as a reference.

Built by Chirag Kode as part of my application for Aikido's Account Executive (South East Asia) role in Singapore.

**Live dashboard:** `index.html` (one self-contained file, served by GitHub Pages from the repo root).

## What a sales leader gets

- **Tier A / B / C** for every account, with the score split into six factors you can see and re-weight live.
- **Entry wedge per account** (which Aikido modules to lead with) and **competitive displacement notes** (Snyk, Checkmarx, Veracode, SonarQube, GitHub Advanced Security, Semgrep, Wiz).
- **Compliance driver** per account: MAS TRM, OJK and Bank Indonesia, BNM RMiT, BSP, Bank of Thailand, State Bank of Vietnam, MAS crypto licensing, SOC 2 / ISO 27001, personal data laws.
- **Routing**: free tier to AE upgrade for small teams, SEA AE for mid-market, AE plus Solutions Engineer for large engineering orgs, Account Manager for existing customers.
- **Trigger feed**: funding, licences, expansion and listings, security hiring and Aikido references, each with its public source and date. Triggers lose half their value every 120 days.
- **Market x segment heatmap** and **pipeline maths** (developers x price per developer x win share, all editable).
- **The 90-day SEA plan** (also in `docs/PLAN.md`).

## Run it

Needs Python 3.10+ and nothing else (standard library only).

```bash
python -m radar.build                       # offline: seed accounts + verified triggers
python -m radar.build --live                # also pull public news and job-board signals
python -m radar.build --today 2026-12-10    # score as of a fixed date
```

It writes `data/radar.json`, `data/radar.csv` (for a CRM import) and `site/index.html`. Copy `site/index.html` to `index.html` to publish.

## How it is built

| File | What it does |
|---|---|
| `data/seed_accounts.json` | The account list and verified triggers, each with a source link |
| `radar/config.py` | Every weight and assumption in one place: segment fit, market priority, compliance pressure, trigger weights, half-life, tiers, personas, wedges, displacement notes |
| `radar/collectors.py` | Live collectors: Google News RSS per account (tagged into trigger types, including competitor mentions) and public Greenhouse / Lever / Ashby job boards for security, AppSec, DevSecOps and platform roles. Checks robots.txt, caches for a day, waits between calls |
| `radar/score.py` | Turns accounts and triggers into an explainable 0-100 score, tier, route, wedge and angle |
| `radar/build.py` | Runs it all and renders the dashboard |
| `radar/template.html` | The dashboard (vanilla JS, no build step) |

## Scoring in one line

score = segment fit 25 + engineering scale 20 + timing 20 + compliance pressure 15 + market priority 10 + reference pull 10. Change any of them in `radar/config.py` or with the sliders.

## Data rules

- Firm-level public data only: press, news feeds, company job boards, regulator sites.
- No LinkedIn scraping, no personal emails or phone numbers.
- robots.txt is respected; anything disallowed is skipped.
- Security incidents can be tracked as a sector signal, but outreach uses the risk category, never a specific event.
- Engineering scale bands and developer counts are planning assumptions, marked as such. Customers are those named by Aikido or in its Series C coverage.

## Next steps if Aikido used it

1. Swap the seed list for Aikido's CRM accounts and push tiers back as a field.
2. Add first-party signals: free-tier sign-ups by company domain, repo counts, product usage at existing customers.
3. Run `--live` weekly and review new Tier A triggers in the Monday pipeline meeting.
