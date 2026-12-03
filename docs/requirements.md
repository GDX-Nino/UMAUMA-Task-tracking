# UMAUMA Handover Tracker — Requirements Definition (要件定義)

Requirements definition (要件定義) for the UMAUMA Handover Tracker · Dec 3, 2026 · Author: Nino

## 1. Purpose and background (目的・背景)

The tracker replaces the Excel file `UMAUMA_Transition_Handover_Tracker_v13.xlsx` as the single place to run the UMAUMA handover until the January 31 final handover. Decision D16 ("Interim Excel → Pablo tool cutover", mid-December target) calls for it.

The Excel file has grown to 24 sheets (20 hidden), 255 task rows, and formulas that depend on hidden helper sheets. Actual hours and the time log have never been filled in, and next-action notes overwrite each other, so there is no history.

Goals:

1. One live source of truth for tasks, handover responsibilities and management decisions. The app owns the data; Excel becomes an export only.
2. See progress at a glance: tasks done, responsibilities signed off, overdue and blocked items, workload per person.
3. Leave comments on any item and keep a full change history.
4. Export the current status as a simple Excel file and a PDF report for Boku and Horata.
5. Let Linlin and Setara update their own items without editing a shared spreadsheet.

## 2. Scope (対象範囲)

Version 1 covers the four visible sheets of v13 plus the monthly capacity figures. Everything else stays in the archived Excel file.

| Area | v1 | Source in v13 |
| --- | --- | --- |
| Task tracking (one row per person per month) | In | Task Tracker |
| Handover responsibilities, stage progress, sign-off | In | Handover & SOP Master, Stage Links |
| Management decisions | In | Decisions |
| Overview dashboard, milestones | In | Weekly Dashboard |
| Monthly capacity per person | In | Weekly Dashboard section 02, Pablo / Linlin Capacity, Delegation Plan |
| Comments and change history | In (new) | — |
| Excel and PDF export | In (new) | — |
| Daily time log | Out (use Actual h per task) | Time Log (empty) |
| Open Cases, Sarah Review | Out until Sarah's list arrives | Open Cases, Sarah Review |
| Old planning sheets | Out (reference only) | Plan Tasks, Handover Master, Original Japanese Reference, Monthly Scope Review |
| Notifications, reminders by email or Slack | Out | — |

## 3. Users and roles (利用者・権限)

Pablo owns the tracker; Linlin and Setara update their own work; Boku and Horata only read and receive reports.

| User | Role | Can do |
| --- | --- | --- |
| Pablo | Owner / facilitator | Everything: edit all items, add tasks, manage sharing, run imports and exports |
| Linlin | Contributor (handover source) | Update status, hours, next actions; comment; add tasks |
| Setara | Contributor | Same as Linlin |
| Rintaro, Sarah | Optional contributor | Same as Linlin, if added later |
| Boku, Horata | Viewer / report recipient | Read the dashboard or receive the PDF report |

Every comment and change is stored with the person who made it and the time.

## 4. Data model (データ項目)

Six record types replace the v13 sheets; tasks link to responsibilities through Master IDs, which replaces the Stage Links helper sheet.

| Record | Count at import | Key fields |
| --- | --- | --- |
| Task | 255 | Task ID, priority (P1–P3), task, PIC, start, due, est. h, actual h (cumulative), status, next action / blocker, SOP / reference, source task ID, master IDs, workstream, stage, type, estimate treatment, completion criteria, notes, done date |
| Responsibility | 59 (56 original + S-48 to S-50) | Master ID, category, responsibility (Japanese), class A–E, future owner, location (TYO / HYB / LA / TBD), target date, SOP link, acceptance, notes |
| Decision | 16 (D01–D16) | ID, decision, recommendation, approver, target date, status, outcome |
| Comment / change | 0 | item, kind (comment or change), text or field from → to, author, timestamp |
| Capacity | 15 rows (5 people × Nov–Jan) | PIC, month, gross h, safe h, baseline confirmed h, conditional h, note |
| Milestone | 14 | period, focus, target |

Allowed values:

- **Task status:** Not started, In progress, Review, Blocked, Done, On Hold, Proposed, Canceled
- **Stage:** Draft, Lecture, Practice, Update, Review
- **Acceptance:** Not signed off, Accepted, Decision required, Closed / historical
- **Decision status:** Pending, Proposed, Approved, Decided, Deferred, Closed
- **Class:** A full handover · B handover + temporary support · C gradual direction transfer · D historical support · E management decision
- **Task ID patterns:** `T###` (plan task), `T###-PA-11` (per person and month split), `BAU-12-…`, `ADD-` (within budget), `NEW-` (approved extra hours)

## 5. Functional requirements (機能要件)

25 requirements; 21 are built in the current prototype, 2 are built but not yet published, the v13 import is ready but not yet run, and 1 depends on the sharing decision in section 8.

| ID | Requirement | Priority | Prototype |
| --- | --- | --- | --- |
| FR-01 | Overview: % of committed tasks done, with done / total count and estimated hours done | Must | Built |
| FR-02 | Overview: % of responsibilities signed off (accepted / in scope) | Must | Built |
| FR-03 | Overview: alert tiles for overdue, blocked, due this week, pending decisions; click opens the filtered list | Must | Built |
| FR-04 | Overview: burn-down of open tasks, plan vs actual, to Jan 31, with today marker and hover values | Should | Built |
| FR-05 | Overview: handover pipeline bar per stage (Draft → Review), done / linked steps | Must | Built |
| FR-06 | Overview: workload bar per person by state (done, active, not started, overdue, blocked, on hold) | Must | Built |
| FR-07 | Overview: sign-off bar per category | Should | Built |
| FR-08 | Overview: milestone list with the current week highlighted | Should | Built |
| FR-09 | Overview: monthly capacity per person (gross, safe, baseline, conditional, new, actual, headroom) | Should | Built, not published |
| FR-10 | Overview: recent activity feed (comments and changes) | Should | Built |
| FR-11 | Tasks list: search; filter by person, focus, status, workstream, month; sort by due, priority, ID, last update | Must | Built |
| FR-12 | Tasks list: change status directly in the row | Must | Built |
| FR-13 | Task detail panel: edit every field; save records a change entry | Must | Built |
| FR-14 | Add a new task with a unique ID | Must | Built |
| FR-15 | Handover list: filter by category, acceptance, class; stage cells show done / linked; acceptance editable in the row | Must | Built |
| FR-16 | Responsibility detail: edit fields, list linked tasks | Must | Built |
| FR-17 | Decisions list: status editable in the row; late targets highlighted; detail panel to edit | Must | Built |
| FR-18 | Comments on any task, responsibility or decision, with author and time | Must | Built |
| FR-19 | Automatic change history (field: old → new, who, when) | Must | Built |
| FR-20 | Export Excel: Summary, Tasks, Handover, Decisions, Capacity, Comments sheets (flat) | Must | Built |
| FR-21 | Export PDF status report: KPIs, workload, pipeline, capacity, overdue, blocked, due this week, pending decisions, last 7 days of comments | Must | Built |
| FR-22 | One-time import of v13 data (tasks, responsibilities, decisions, milestones, capacity) | Must | Built, not yet run |
| FR-23 | Class A–E definitions shown in the handover view | Could | Built, not published |
| FR-24 | Contributors without a Claude seat can send status, hours and comments | Must | Depends on section 8 |
| FR-25 | Install as a desktop app on Pablo's Mac | Could | Built (button appears when available) |

## 6. Business rules and calculations (業務ルール・計算)

All figures are recalculated live from the data and today's date (Asia/Tokyo); nothing is typed in by hand.

**Focus** (same logic as the v13 Focus formula, checked in this order):

1. Status Done or Canceled → Closed
2. Status Blocked → Blocked
3. Status On Hold or Proposed → Hold / conditional
4. Due before today → Overdue
5. Due today → Today
6. Due by Sunday of the current week (weeks start Monday) → This week
7. Start on or before today → Ongoing
8. Otherwise → Later

**Progress definitions:**

- **Committed tasks** = all tasks except Proposed, On Hold and Canceled. Tasks done % = Done ÷ committed.
- **Hours done** = sum of est. h of Done tasks ÷ sum of est. h of committed tasks.
- **Responsibilities signed off %** = Accepted ÷ (all responsibilities except Closed / historical). At import: 0 of 48.
- **Stage pipeline** = for each stage, linked task steps that are Done ÷ all linked steps (a task linked to 3 master IDs counts 3 times, as in v13). Canceled tasks are excluded.
- **Burn-down plan** = committed tasks due after each week end; **actual** = committed tasks not yet done at that week end, using the date each task was set to Done.

**Capacity:**

- **New committed h** = est. h of `NEW-` tasks for that person and month, excluding Proposed, On Hold and Canceled (same as v13).
- **Actual logged h** = sum of actual h entered on that person's tasks for the month; blank when nothing is entered.
- **Headroom** = safe h − baseline confirmed h − new committed h. Rows marked partial or not estimated show their note instead of a number.

**Recording rules:**

- Setting a task to Done stores the done date; moving it out of Done clears it.
- Every save writes one change entry listing each changed field (old → new). Empty and blank values count as the same, so no false changes are logged.
- Actual h is cumulative per person per month, as in v13. A task that crosses months is split into one row per month.

## 7. Non-functional requirements (非機能要件)

No servers to run: the app is a Claude artifact, and its data lives in that artifact's database under GDX's Claude account.

| Area | Requirement |
| --- | --- |
| Platform | Runs in Claude (web or desktop app); can be installed as a Mac app from the Claude desktop app. No self-hosting. |
| Data location | Artifact database on claude.ai under the GDX account; deleted if the artifact is deleted. Not on a public website. |
| Access | Private to the owner until shared. Share with named people only, not the whole organization. Viewers and Commenters read only; Contributors and Editors write. |
| Concurrency | Changes appear live for everyone. Last save wins per item; each save is logged, so an overwrite can be seen and undone by hand. |
| Capacity | Up to 25,000 records; expected use is under 1,000 (330 imported + comments). |
| Performance | Dashboard loads in a few seconds; filters respond instantly for 255+ tasks. Shows a notice if data cannot be reached within 10 seconds. |
| Languages | English interface; Japanese responsibility and category names display as is, including in the PDF. |
| Devices | Works at desktop width and on a phone (tables stack below 600 px). Light and dark mode. |
| Backup | Weekly Excel export kept in the UMAUMA Drive folder (owner's task). |
| Security | No passwords or customer personal data in the tracker. All text from users is displayed as plain text. |

## 8. Sharing when Linlin and Setara have no Claude seat (共有方法)

Recommended: ask the GDX Claude admin for two seats (option 1); if that is not possible, use a Google Sheet as their update channel (option 2).

| Option | How it works | Pros | Cons |
| --- | --- | --- | --- |
| 1. Add GDX Claude seats | Share the app with Linlin and Setara by name as Contributors | Live editing and comments for everyone; data stays in the company account; no extra build | Needs admin approval and seat cost |
| 2. Google Sheet update channel | Linlin and Setara add rows to a "Team updates" sheet in Drive (task ID, new status, actual h, comment). When Pablo opens the app, it reads the sheet through his Google Drive connection and applies the updates, logging who sent each one | No new accounts; they only touch a simple sheet | Not live (updates arrive when Pablo opens the app); needs a small extra build and a fixed sheet format |
| 3. Personal Claude accounts | Invite outside accounts by email, if GDX sharing settings allow | No extra build | Company handover data in personal accounts; may be blocked by admin. Not recommended |
| 4. Shared file in Drive, no Claude | Local HTML app with a data file in a shared Drive folder | Works for everyone | No live sync; two people saving at once can overwrite each other; Chrome only |

In every option, Boku and Horata can receive the PDF report without any account.

## 9. Migration and cutover (移行計画)

Cut over on Monday Dec 14 (D16 target), after one week of running the app next to Excel. Proposed dates; to be confirmed with Linlin and Boku.

| # | Step | Owner | Target |
| --- | --- | --- | --- |
| 1 | Review and approve this requirements definition | Linlin, Boku | Dec 5 |
| 2 | Decide the sharing option (section 8) | Boku / admin | Dec 5 |
| 3 | Freeze the Excel file: last edits made, then no more changes | Pablo | Dec 7 |
| 4 | Publish the latest app version and import the frozen Excel (re-extract if v13 changed after Dec 1) | Pablo, Claude | Dec 7 |
| 5 | Check the import: 255 tasks, 59 responsibilities, 16 decisions; overdue and accepted counts match Excel | Pablo | Dec 8 |
| 6 | Set up sharing or the Google Sheet update channel; short walkthrough for Linlin and Setara | Pablo | Dec 10 |
| 7 | Pilot: Friday weekly review run from the app and the PDF report | Pablo, team | Dec 11 |
| 8 | Cutover: the app is the only place to update; Excel archived read-only in Drive | Pablo | Dec 14 |
| 9 | Review after December month-end reporting; adjust fields and report | Pablo, Linlin | Jan 8 |

## 10. Acceptance criteria (受入基準)

The tracker is accepted for cutover when all of these are checked:

- [ ] Imported counts match Excel: 255 tasks, 59 responsibilities, 16 decisions, 14 milestones, 15 capacity rows
- [ ] On the same date, the app's overdue, blocked and due-this-week counts match the Excel Weekly Dashboard
- [ ] Capacity headroom for Pablo (Nov +10.45, Dec −4.8, Jan +16.7) and Setara (Dec, Jan +5.76) matches Excel
- [ ] A status change and a comment made by one user appear for another user without reloading
- [ ] Every change shows who made it and when
- [ ] Excel export opens in Excel with all six sheets; PDF report shows Japanese text correctly
- [ ] Linlin and Setara can update their items through the chosen sharing option
- [ ] One Friday weekly review has been run from the app

## 11. Open questions (未決事項)

- [ ] Can GDX add Claude seats for Linlin and Setara, or do we use the Google Sheet update channel? (Boku / admin)
- [ ] Should Boku and Horata get view access to the live app, or only the PDF report?
- [ ] Which day is the Excel freeze and import? (proposed Dec 7)
- [ ] Should headline progress count Proposed tasks once they are confirmed, or only from their confirmation date?
- [ ] Is a daily time log needed later, or is cumulative actual h per person and month enough?
- [ ] When Sarah's full list arrives, add it as responsibilities (S- IDs) or as a separate list?
- [ ] Who may edit capacity figures (gross, safe, baseline), and should changes need Boku's approval?
- [ ] Do Open Cases (Linlin's existing cases) need to be tracked in the app from December?
