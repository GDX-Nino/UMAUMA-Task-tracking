# UMAUMA Task tracking

Handover tracker for the UMAUMA transition (Nov 2026 – Jan 31, 2027). It replaces `UMAUMA_Transition_Handover_Tracker_v13.xlsx`: from cutover on, the app owns the data and Excel is only an export.

Requirements: [docs/requirements.md](docs/requirements.md) (also posted as a GitHub issue).

## What it does

- **Overview:** % of committed tasks done, % of responsibilities signed off, alerts (overdue, blocked, due this week, pending decisions), burn-down to Jan 31, handover stage pipeline, workload per person, sign-off by category, monthly capacity, milestones, recent activity.
- **Tasks / Handover / Decisions:** filters, inline status changes, a side panel to edit every field, comments and an automatic change history.
- **Export:** a flat Excel file (Summary, Tasks, Handover, Decisions, Capacity, Comments) and a PDF status report.

## How it runs

The app is a single HTML page published as a Claude artifact. Its data lives in the artifact's shared database under GDX's Claude account, so there is no server to host. It can be installed as a Mac app from the Claude desktop app.

Capabilities the page declares: `db` (shared data), `user` (names on comments and changes), `downloads` (exports), `desktop` (install as an app).

## Repository layout

| Path | What |
| --- | --- |
| `app/index.html` | The tracker page (HTML, CSS and JavaScript in one file) |
| `scripts/extract_seed.py` | Excel v13 → `app/seed.json` for the one-time import |
| `docs/requirements.md` | Requirements definition (要件定義) |

## Updating the app

1. Edit `app/index.html` on a branch and open a pull request for review.
2. After merge, republish the page to the existing artifact (ask Claude to publish `app/index.html` to the UMAUMA Handover Tracker artifact). The data in the database is kept across republishes.

## One-time import (at the Excel freeze)

```bash
pip install openpyxl
python3 scripts/extract_seed.py path/to/UMAUMA_Transition_Handover_Tracker_v13.xlsx app/seed.json
```

Publish `app/index.html` together with `app/seed.json`, open the app and press **Import v13 data**. The button only shows while the database is empty.

## Data and privacy

`seed.json` and Excel files contain internal handover data and are git-ignored. Keep this repository private.
