#!/usr/bin/env python3
"""Compare two state.json files; email a fresh-rain report if appropriate.

Run after build_site.py inside the GitHub Action:
    python3 detect_and_notify.py prev/state.json site/state.json

Reads SMTP_USER, SMTP_PASS, SMTP_FROM, REPORT_TO from environment.
Exits 0 in normal cases (whether it sent or not). Exits non-zero only on
unexpected errors so the workflow doesn't fail loudly when there's just no
rain to report.
"""

import json
import os
import sys
from datetime import date, timedelta
from typing import Optional

# Reuse the script's existing SMTP plumbing — it falls back to env vars on
# non-macOS systems, which is exactly what the GitHub Action needs.
from noaa_rainfall import send_email


SOURCE_LABELS = {
    "palo_alto_estimate": "Palo Alto (estimate)",
    "redwood_city": "Redwood City",
    "san_jose": "San Jose Apt",
    "sfo": "SFO",
}

# Order in which sources show up in the email.
SOURCE_ORDER = ["palo_alto_estimate", "redwood_city", "san_jose", "sfo"]


def load_state(path: str) -> dict:
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


# A newly published rainy day counts as fresh rain only if it is this recent
# (relative to the run's Pacific date). Older arrivals are archival catch-up.
FRESH_WINDOW_DAYS = 2


def _fp_map(entries: list[str]) -> dict[str, float]:
    out: dict[str, float] = {}
    for entry in entries:
        try:
            date_str, precip_str = entry.split(":", 1)
            out[date_str] = float(precip_str)
        except ValueError:
            continue
    return out


def classify_changes(prev_state: dict, new_state: dict) -> tuple[dict, dict]:
    """Split rain changes into fresh rain and corrections to past days.

    Returns (fresh, revised):
      fresh   {key: [(date, precip), ...]} — newly published rainy days after
              the source's previous last day, within FRESH_WINDOW_DAYS of the run.
      revised {key: [(date, before, after), ...]} — any other change touching a
              rainy value: an old day backfilled (before None), a value changed,
              or a day withdrawn (after None).

    xian's rule, 2026-12-01: old-day updates still email, but under their own
    template so they never read as new rain.
    """
    prev_fps = prev_state.get("fingerprints", {})
    new_fps = new_state.get("fingerprints", {})
    run_day = date.fromisoformat(new_state.get("last_run", "")[:10]) \
        if new_state.get("last_run") else date.today()
    fresh_from = (run_day - timedelta(days=FRESH_WINDOW_DAYS)).isoformat()
    fresh: dict = {}
    revised: dict = {}
    for key in sorted(set(prev_fps) | set(new_fps)):
        before_map = _fp_map(prev_fps.get(key, []))
        after_map = _fp_map(new_fps.get(key, []))
        prev_last = max(before_map) if before_map else ""
        for d in sorted(set(before_map) | set(after_map)):
            b, a = before_map.get(d), after_map.get(d)
            if b == a or ((b or 0) <= 0 and (a or 0) <= 0):
                continue
            if b is None and d > prev_last and d >= fresh_from:
                fresh.setdefault(key, []).append((d, a))
            else:
                revised.setdefault(key, []).append((d, b, a))
    return fresh, revised


def _ordered(keys) -> list[str]:
    keys = list(keys)
    return [k for k in SOURCE_ORDER if k in keys] + [
        k for k in keys if k not in SOURCE_ORDER
    ]


def _footer(new_state: dict, public_url: Optional[str]) -> list[str]:
    lines = [f"Run: {new_state.get('last_run', '(unknown)')}"]
    if public_url:
        lines += ["", f"Live dashboard: {public_url}"]
    return lines


def build_report(fresh: dict, new_state: dict, public_url: Optional[str]) -> str:
    lines = ["New rainfall recorded since the last run.", ""]
    for key in _ordered(fresh):
        lines.append(f"  {SOURCE_LABELS.get(key, key)}")
        for date_str, precip in fresh[key]:
            lines.append(f"    {date_str}   {precip:5.2f} in")
        lines.append("")
    return "\n".join(lines + _footer(new_state, public_url))


def build_revision_report(revised: dict, new_state: dict,
                          public_url: Optional[str]) -> str:
    """Template for corrections to past days — explicitly not new rain."""
    def fmt(v: Optional[float]) -> str:
        return "no data" if v is None else f"{v:.2f} in"

    lines = [
        "NOT NEW RAIN. These past days' totals were filled in or corrected,",
        "usually because the NOAA archive caught up late.",
        "",
    ]
    for key in _ordered(revised):
        lines.append(f"  {SOURCE_LABELS.get(key, key)}")
        for d, b, a in revised[key]:
            kind = ("backfilled" if b is None
                    else "withdrawn" if a is None else "revised")
            lines.append(f"    {d}   {fmt(b):>8} -> {fmt(a):<8}  {kind}")
        lines.append("")
    if "palo_alto_estimate" in revised:
        lines += ["Palo Alto is an estimate from San Jose and Redwood City, so",
                  "it changes whenever either station's past days change.", ""]
    return "\n".join(lines + _footer(new_state, public_url))


def revision_subject(revised: dict) -> str:
    days = sorted({d for rows in revised.values() for d, _, _ in rows})
    first, last = (date.fromisoformat(x).strftime("%b %-d") for x in (days[0], days[-1]))
    span = first if first == last else f"{first} to {last}"
    return f"Rainfall data revised for past days ({span}) — not new rain"


def hold_baseline(prev_state: dict, new_state: dict, revised: dict,
                  new_path: str) -> dict:
    """NCEI was down, so this build's past days came from IEM alone, which lacks
    some days NCEI has (RWC Nov 14 on 12-24). Report no past-day changes, and
    write the previous baseline forward with only the new tail days added, so
    the build after recovery doesn't read the gap as a backfill either.
    Fresh rain is still reported. Returns the (empty) revisions to report."""
    if revised:
        held = "; ".join(f"{k} {d}: {b} -> {a}" for k, v in sorted(revised.items())
                         for d, b, a in v)
        print("NCEI down this build — holding past-day change(s) back, keeping "
              f"the last full baseline: {held}")
    prev_fps = prev_state.get("fingerprints", {})
    merged = {}
    for key, entries in new_state.get("fingerprints", {}).items():
        old = prev_fps.get(key)
        if not old:
            merged[key] = entries
            continue
        last = max(e.split(":", 1)[0] for e in old)
        merged[key] = sorted(old + [e for e in entries if e.split(":", 1)[0] > last])
    new_state["fingerprints"] = merged
    with open(new_path, "w") as f:
        json.dump(new_state, f, indent=2)
    return {}


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: detect_and_notify.py PREV_STATE NEW_STATE", file=sys.stderr)
        return 2

    prev = load_state(sys.argv[1])
    new = load_state(sys.argv[2])

    # First-run safety: if there's no previous state at all, every record
    # in `new` would look "fresh" and we'd email the entire season. Skip.
    if not prev.get("fingerprints"):
        print("No previous fingerprints — first run, skipping notification.")
        return 0

    fresh, revised = classify_changes(prev, new)

    if new.get("ncei_up") is False:
        revised = hold_baseline(prev, new, revised, sys.argv[2])

    if not fresh and not revised:
        print("No fresh rain detected — skipping email.")
        return 0

    if fresh:
        print(f"Fresh rain detected: { {k: len(v) for k, v in fresh.items()} }")
    if revised:
        print(f"Past-day revisions detected: { {k: len(v) for k, v in revised.items()} }")

    to_addr = os.environ.get("REPORT_TO")
    if not to_addr:
        print("REPORT_TO not set — would have emailed, but cannot.", file=sys.stderr)
        return 0

    if not (os.environ.get("SMTP_USER") and os.environ.get("SMTP_PASS")):
        print(
            "SMTP_USER/SMTP_PASS not set — would have emailed, but cannot.",
            file=sys.stderr,
        )
        return 0

    public_url = os.environ.get("PUBLIC_URL")
    emails = []
    if fresh:
        emails.append(("fresh-rain", build_report(fresh, new, public_url), None))
    if revised:
        emails.append(("revision", build_revision_report(revised, new, public_url),
                       revision_subject(revised)))
    for label, report, subject in emails:
        try:
            send_email(report, to_addr, subject=subject)
            print(f"Report emailed ({label}).")
        except SystemExit as exc:
            # send_email calls sys.exit(1) on bad creds — don't let a
            # notification failure block the site deploy.
            print(f"WARNING: send_email exited ({label}): {exc}", file=sys.stderr)
            print("Site deploy will continue without the email.", file=sys.stderr)
        except Exception as exc:
            print(f"WARNING: Failed to send {label} email: {exc}", file=sys.stderr)
            print("Site deploy will continue without the email.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
