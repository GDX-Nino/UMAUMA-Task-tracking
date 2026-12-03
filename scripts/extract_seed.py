#!/usr/bin/env python3
"""Turn the UMAUMA handover Excel tracker (v13 layout) into app/seed.json.

The app's one-time "Import v13 data" button reads seed.json and writes every
record into the tracker's shared database. Run this on the day the Excel file
is frozen, then publish index.html together with the new seed.json.

Usage:
    python3 scripts/extract_seed.py path/to/UMAUMA_Transition_Handover_Tracker_v13.xlsx app/seed.json

Needs: pip install openpyxl
seed.json contains internal handover data and is git-ignored on purpose.
"""
import collections
import datetime
import json
import sys

import openpyxl


def iso(v):
    """Excel serial number or datetime -> 'YYYY-MM-DD' (None if empty)."""
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(v))).isoformat()
    if isinstance(v, datetime.datetime):
        return v.date().isoformat()
    if isinstance(v, datetime.date):
        return v.isoformat()
    return str(v)


def s(v):
    return "" if v is None else str(v).strip()


def num(v):
    return round(v, 2) if isinstance(v, (int, float)) else None


def rows(ws, header_row):
    hdr = [c.value for c in ws[header_row]]
    for i, r in enumerate(ws.iter_rows(min_row=header_row + 1, values_only=True)):
        yield i, dict(zip(hdr, r))


def main(src, out):
    wb = openpyxl.load_workbook(src)                 # formulas (for raw values)
    wbv = openpyxl.load_workbook(src, data_only=True)  # cached values (capacity)

    tasks = []
    for i, d in rows(wb["Task Tracker"], 4):
        if not d["Task / deliverable"]:
            continue
        tasks.append(dict(
            id=s(d["Task ID"]), pri=s(d["Priority"]), title=s(d["Task / deliverable"]), pic=s(d["PIC"]),
            start=iso(d["Start"]), due=iso(d["Due"]), est=num(d["Est. h"]),
            status=s(d["Status"]) or "Not started", act=num(d["Actual h"]),
            next=s(d["Next action / blocker"]), sop=s(d["SOP / reference"]), src=s(d["Source task ID"]),
            mids=[m for m in s(d["Master IDs"]).strip("|").split("|") if m], ws=s(d["Workstream"]),
            stage=s(d["Stage"]), type=s(d["Type"]), treat=s(d["Estimate treatment"]),
            crit=s(d["Completion criteria"]), notes=s(d["Source / notes"]), order=i))

    master = []
    for i, d in rows(wb["Handover & SOP Master"], 4):
        if d["Master ID"] is None:
            continue
        master.append(dict(
            id=s(d["Master ID"]), cat=s(d["カテゴリー"]), name=s(d["元タスク名"]), cls=s(d["Type"]),
            owner=s(d["Future owner (proposed)"]), loc=s(d["Location"]), target=iso(d["Target"]),
            sop=s(d["SOP link"]), acc=s(d["Acceptance"]), notes=s(d["Notes / decision"]), order=i))

    decisions = []
    for i, d in rows(wb["Decisions"], 4):
        if not d["ID"]:
            continue
        decisions.append(dict(
            id=s(d["ID"]), title=s(d["Decision"]), rec=s(d["Recommendation"]), approver=s(d["Approver"]),
            target=iso(d["Target"]), outcome=s(d["Decision / outcome"]), status=s(d["Status"]) or "Pending", order=i))

    dash = wb["Weekly Dashboard"]
    milestones = [dict(period=s(dash[f"A{r}"].value), focus=s(dash[f"C{r}"].value), target=s(dash[f"E{r}"].value))
                  for r in range(40, 54) if dash[f"A{r}"].value]

    dv = wbv["Weekly Dashboard"]
    cap_rows = []
    for r in range(19, 34):
        v = [dv.cell(r, c).value for c in range(1, 11)]
        if not v[9] or not isinstance(v[8], datetime.datetime):
            continue
        cap_rows.append(dict(pic=v[9], month=v[8].strftime("%Y-%m"), gross=num(v[1]), safe=num(v[2]),
                             base=num(v[3]), cond=num(v[4]), note=v[7] if isinstance(v[7], str) else ""))
    capacity = dict(rows=cap_rows, notes=[s(dv["A35"].value), s(dv["A36"].value)])

    data = dict(version="v13", tasks=tasks, master=master, decisions=decisions,
                milestones=milestones, capacity=capacity)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    dup = [k for k, n in collections.Counter(t["id"] for t in tasks).items() if n > 1]
    print(f"tasks {len(tasks)} · responsibilities {len(master)} · decisions {len(decisions)} · "
          f"milestones {len(milestones)} · capacity rows {len(cap_rows)}")
    if dup:
        print("WARNING duplicate task IDs:", dup)
    if not cap_rows or all(r["base"] is None for r in cap_rows):
        print("WARNING capacity values are empty: open the file in Excel, save it once (to refresh formula results), and rerun.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
