#!/usr/bin/env python3
"""
NOAA Rainfall Tracker for Palo Alto, CA

Fetches daily precipitation data from the NOAA NCEI public API (no token required)
for the current rain season (October 1 through today) and generates a report.
Can optionally send the report via email.

Usage:
    python noaa_rainfall.py                    # Print report to console
    python noaa_rainfall.py --email you@x.com  # Also email the report
    python noaa_rainfall.py --json             # Output raw JSON
    python noaa_rainfall.py --csv              # Output CSV

First-time email setup (stores credentials in macOS Keychain):
    python noaa_rainfall.py --setup-email

Data source:
    NOAA NCEI Access Data Service (public, no auth)
    https://www.ncei.noaa.gov/access/services/data/v1
    Stations tried (in order): Palo Alto, Redwood City, San Jose Airport, SFO Airport
"""

import argparse
import csv
import html
import http.client
import io
import json
import platform
import smtplib
import subprocess
import sys
import time
from datetime import date, datetime, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Optional
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
NOAA_API_BASE = "https://www.ncei.noaa.gov/access/services/data/v1"


class NoaaUnavailable(Exception):
    """NCEI didn't answer (HTTP error, unreachable, or read timeout)."""

DATASET = "daily-summaries"
DATA_TYPES = "PRCP"              # Precipitation (tenths of mm from GHCND)
DATA_TYPES_TEMP = "TMAX,TMIN"    # Daily high/low
UNITS = "standard"               # API returns inches/Fahrenheit when units=standard

# Stations to try, in order of preference.
# Redwood City is closest to Palo Alto with reliable data;
# the Palo Alto COOP station (USC00046646) has been inactive.
# Airport stations (USW*) are automated and always reporting.
STATIONS = [
    ("USC00047339", "Redwood City, CA"),
    ("USW00023293", "San Jose Airport, CA"),
    ("USW00023234", "SFO Airport, CA"),
]
DEFAULT_STATION_ID = STATIONS[0][0]
DEFAULT_STATION_NAME = STATIONS[0][1]


def _rain_season_start(today: date) -> date:
    """Return October 1 of the current rain season.

    The rain season runs Oct 1 – Sep 30.  If today is Jan–Sep, the season
    started the previous October.
    """
    if today.month >= 10:
        return date(today.year, 10, 1)
    return date(today.year - 1, 10, 1)


def fetch_rainfall(start: date, end: date, station_id: str = DEFAULT_STATION_ID,
                   debug: bool = False) -> list[dict]:
    """Fetch daily precipitation from the NOAA NCEI public API.

    Returns a list of dicts with keys: date, precipitation_in.
    The API caps at ~one year per call, so we chunk if needed.
    """
    all_records: list[dict] = []
    chunk_start = start

    while chunk_start <= end:
        # API allows roughly one year per request
        chunk_end = min(end, chunk_start.replace(year=chunk_start.year + 1) - timedelta(days=1))

        params = {
            "dataset": DATASET,
            "dataTypes": DATA_TYPES,
            "stations": station_id,
            "startDate": chunk_start.isoformat(),
            "endDate": chunk_end.isoformat(),
            "format": "json",
            "units": UNITS,
        }

        url = f"{NOAA_API_BASE}?{urlencode(params)}"
        req = Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})

        try:
            body = _fetch_body(req, timeout=30)
        except HTTPError as exc:
            raise NoaaUnavailable(f"NOAA API returned HTTP {exc.code} for {url}") from exc
        except (OSError, http.client.HTTPException) as exc:
            raise NoaaUnavailable(f"Could not reach NOAA API: {getattr(exc, 'reason', exc)}") from exc

        if debug:
            print(f"DEBUG URL: {url}", file=sys.stderr)
            print(f"DEBUG response ({len(body)} bytes): {body[:500]}", file=sys.stderr)

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            # Empty response means no data for that range (e.g., future dates)
            if debug:
                print(f"DEBUG: JSONDecodeError, body was: {body[:500]!r}", file=sys.stderr)
            data = []

        if isinstance(data, dict):
            # Single record comes back as a dict instead of a list
            data = [data]

        for rec in data:
            rec_date = rec.get("DATE", "")[:10]
            prcp = rec.get("PRCP")
            if rec_date and prcp is not None:
                all_records.append({
                    "date": rec_date,
                    "precipitation_in": float(prcp),
                })

        chunk_start = chunk_end + timedelta(days=1)

    # Sort chronologically
    all_records.sort(key=lambda r: r["date"])
    return all_records


def fetch_temperature(start: date, end: date, station_id: str = DEFAULT_STATION_ID,
                      debug: bool = False) -> list[dict]:
    """Fetch daily high/low temperature from the NOAA NCEI public API.

    Returns a list of dicts with keys: date, tmax_f, tmin_f. Either may be
    None if the station didn't report that reading on a given date.
    """
    all_records: list[dict] = []
    chunk_start = start

    while chunk_start <= end:
        chunk_end = min(end, chunk_start.replace(year=chunk_start.year + 1) - timedelta(days=1))

        params = {
            "dataset": DATASET,
            "dataTypes": DATA_TYPES_TEMP,
            "stations": station_id,
            "startDate": chunk_start.isoformat(),
            "endDate": chunk_end.isoformat(),
            "format": "json",
            "units": UNITS,
        }

        url = f"{NOAA_API_BASE}?{urlencode(params)}"
        req = Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})

        try:
            body = _fetch_body(req, timeout=30)
        except HTTPError as exc:
            raise NoaaUnavailable(f"NOAA API returned HTTP {exc.code} for {url}") from exc
        except (OSError, http.client.HTTPException) as exc:
            raise NoaaUnavailable(f"Could not reach NOAA API: {getattr(exc, 'reason', exc)}") from exc

        if debug:
            print(f"DEBUG URL: {url}", file=sys.stderr)
            print(f"DEBUG response ({len(body)} bytes): {body[:500]}", file=sys.stderr)

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            if debug:
                print(f"DEBUG: JSONDecodeError, body was: {body[:500]!r}", file=sys.stderr)
            data = []

        if isinstance(data, dict):
            data = [data]

        for rec in data:
            rec_date = rec.get("DATE", "")[:10]
            tmax = rec.get("TMAX")
            tmin = rec.get("TMIN")
            if rec_date and (tmax is not None or tmin is not None):
                all_records.append({
                    "date": rec_date,
                    "tmax_f": float(tmax) if tmax is not None else None,
                    "tmin_f": float(tmin) if tmin is not None else None,
                })

        chunk_start = chunk_end + timedelta(days=1)

    all_records.sort(key=lambda r: r["date"])
    return all_records


# ---------------------------------------------------------------------------
# IEM (Iowa Environmental Mesonet) — near-real-time ASOS observations
# ---------------------------------------------------------------------------

IEM_API_BASE = "https://mesonet.agron.iastate.edu/api/1/daily.json"
# Sent on every request. IEM began refusing Python's default User-Agent with 403
# on 2026-12-31 (it also now redirects to iem.weather.im, which urllib follows).
USER_AGENT = "weather.dinp.xyz (build_site.py)"


class IemUnavailable(RuntimeError):
    """IEM could not be read after retries. Fatal on purpose: see _fetch_body."""


def _fetch_body(req: Request, timeout: int, tries: int = 3) -> str:
    """Open *req* and return the decoded body, retrying transient failures.

    Retries any OSError (URLError, TimeoutError, SSLError, connection resets —
    including ones raised mid-read, which urlopen does not wrap) and HTTP 5xx.
    A 4xx is raised at once. After the last try the error is re-raised for the
    caller to handle. Added 2026-12-02 after a TLS alert from IEM mid-read
    failed the hourly build (run 46932681608).
    """
    delays = [3, 10]
    for attempt in range(tries):
        try:
            with urlopen(req, timeout=timeout) as resp:
                return resp.read().decode()
        except HTTPError as exc:
            if exc.code < 500 or attempt == tries - 1:
                raise
        except (OSError, http.client.HTTPException):
            # HTTPException covers IncompleteRead: a body cut off mid-read,
            # which is not an OSError (failed run 50509988381, 2026-12-19).
            if attempt == tries - 1:
                raise
        time.sleep(delays[min(attempt, len(delays) - 1)])
    raise AssertionError("unreachable")


def fetch_rainfall_iem(station_icao: str, network: str,
                       start: date, end: date,
                       debug: bool = False) -> list[dict]:
    """Fetch daily precipitation from the Iowa Environmental Mesonet.

    IEM serves ASOS/AWOS station data with near-zero lag (often same-day),
    filling the gap left by NCEI's multi-day processing pipeline.  The API
    is per-month, so we iterate months in the date range.

    Returns the same [{date, precipitation_in}, ...] format as fetch_rainfall.
    """
    all_records: list[dict] = []
    cur = start.replace(day=1)

    while cur <= end:
        params = {
            "station": station_icao,
            "network": network,
            "year": str(cur.year),
            "month": str(cur.month),
        }
        url = f"{IEM_API_BASE}?{urlencode(params)}"
        req = Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})

        if debug:
            print(f"DEBUG IEM URL: {url}", file=sys.stderr)

        try:
            body = _fetch_body(req, timeout=30)
        except (OSError, http.client.HTTPException) as exc:
            # Fatal, not skipped: IEM supplies the recent days NCEI hasn't
            # published, so a skipped month would drop them from state.json and
            # detect_and_notify would mail a false "withdrawn" correction (and a
            # false "backfilled" one on recovery). Failing the build instead
            # leaves the last good site live and sends nothing.
            raise IemUnavailable(f"IEM {station_icao} {cur.year}-{cur.month:02d}: {exc}") from exc

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            data = {}

        for rec in data.get("data", []):
            rec_date = rec.get("date", "")[:10]
            precip = rec.get("precip")
            if rec_date and precip is not None:
                # IEM reports trace precipitation as 0.0001; round to
                # hundredths to match NCEI's reporting convention.
                precip_val = round(float(precip), 2)
                if start.isoformat() <= rec_date <= end.isoformat():
                    all_records.append({
                        "date": rec_date,
                        "precipitation_in": precip_val,
                    })

        if cur.month == 12:
            cur = cur.replace(year=cur.year + 1, month=1)
        else:
            cur = cur.replace(month=cur.month + 1)

    all_records.sort(key=lambda r: r["date"])
    return all_records


NWS_API_BASE = "https://api.weather.gov"
# Hourly METAR cadence means a healthy station should never be older than
# this; past it, treat the reading as stale rather than live (xian's call,
# 2026-10-20, after KPAO's station stalled for 8+ hours on 2026-10-19).
LIVE_READING_STALE_AFTER = timedelta(minutes=90)


def fetch_nws_current_observation(icao: str, debug: bool = False) -> Optional[dict]:
    """Fetch the latest live METAR observation for an ICAO station from the
    NWS API (free, no auth, CORS-enabled — confirmed via `access-control-
    allow-origin: *` on the response, which is also what lets the browser-
    side JS refresh this directly without a backend).

    Returns {"temp_f": float, "observed_at": <aware datetime, UTC>} or None
    on any failure (station outage, malformed/missing temperature, network
    error) — this is a supplementary live reading, not an archival source,
    so a miss here must never break the page; callers fall back to the
    build-time daily high/low that already exists.
    """
    url = f"{NWS_API_BASE}/stations/{icao}/observations/latest"
    req = Request(url, headers={
        "Accept": "application/geo+json",
        "User-Agent": USER_AGENT,
    })
    try:
        body = _fetch_body(req, timeout=15)
    except (OSError, http.client.HTTPException) as exc:
        if debug:
            print(f"DEBUG NWS current-obs error for {icao}: {exc}", file=sys.stderr)
        return None

    try:
        data = json.loads(body)
        props = data["properties"]
        temp_c = props["temperature"]["value"]
        observed_at = datetime.fromisoformat(props["timestamp"])
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        if debug:
            print(f"DEBUG NWS current-obs parse error for {icao}: {exc}", file=sys.stderr)
        return None

    if temp_c is None:
        return None

    return {"temp_f": temp_c * 9 / 5 + 32, "observed_at": observed_at}


def merge_rainfall_records(primary: list[dict],
                           supplement: list[dict]) -> list[dict]:
    """Merge two record lists, preferring *primary* (NCEI) for any shared date."""
    primary_dates = {r["date"] for r in primary}
    merged = list(primary)
    for r in supplement:
        if r["date"] not in primary_dates:
            merged.append(r)
    merged.sort(key=lambda r: r["date"])
    return merged


def fetch_temperature_iem(station_icao: str, network: str,
                          start: date, end: date,
                          debug: bool = False) -> list[dict]:
    """Fetch daily high/low temperature from the Iowa Environmental Mesonet.

    Same near-real-time gap-fill role as fetch_rainfall_iem, but for
    max_tmpf/min_tmpf instead of precip.
    """
    all_records: list[dict] = []
    cur = start.replace(day=1)

    while cur <= end:
        params = {
            "station": station_icao,
            "network": network,
            "year": str(cur.year),
            "month": str(cur.month),
        }
        url = f"{IEM_API_BASE}?{urlencode(params)}"
        req = Request(url, headers={"Accept": "application/json", "User-Agent": USER_AGENT})

        if debug:
            print(f"DEBUG IEM URL: {url}", file=sys.stderr)

        try:
            body = _fetch_body(req, timeout=30)
        except (OSError, http.client.HTTPException) as exc:
            # Fatal, not skipped: IEM supplies the recent days NCEI hasn't
            # published, so a skipped month would drop them from state.json and
            # detect_and_notify would mail a false "withdrawn" correction (and a
            # false "backfilled" one on recovery). Failing the build instead
            # leaves the last good site live and sends nothing.
            raise IemUnavailable(f"IEM {station_icao} {cur.year}-{cur.month:02d}: {exc}") from exc

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            data = {}

        for rec in data.get("data", []):
            rec_date = rec.get("date", "")[:10]
            tmax = rec.get("max_tmpf")
            tmin = rec.get("min_tmpf")
            if (rec_date and (tmax is not None or tmin is not None)
                    and start.isoformat() <= rec_date <= end.isoformat()):
                all_records.append({
                    "date": rec_date,
                    "tmax_f": float(tmax) if tmax is not None else None,
                    "tmin_f": float(tmin) if tmin is not None else None,
                })

        if cur.month == 12:
            cur = cur.replace(year=cur.year + 1, month=1)
        else:
            cur = cur.replace(month=cur.month + 1)

    all_records.sort(key=lambda r: r["date"])
    return all_records


def merge_temperature_records(primary: list[dict],
                              supplement: list[dict]) -> list[dict]:
    """Merge two temperature record lists, preferring *primary* (NCEI)."""
    primary_dates = {r["date"] for r in primary}
    merged = list(primary)
    for r in supplement:
        if r["date"] not in primary_dates:
            merged.append(r)
    merged.sort(key=lambda r: r["date"])
    return merged


def format_report(records: list[dict], season_start: date, today: date,
                  station_id: str = DEFAULT_STATION_ID,
                  station_name: str = DEFAULT_STATION_NAME) -> str:
    """Build a human-readable rainfall report."""
    lines: list[str] = []

    lines.append("=" * 62)
    lines.append(f"  NOAA Daily Rainfall Report — {station_name}")
    lines.append(f"  Rain season: {season_start.strftime('%b %d, %Y')} – {today.strftime('%b %d, %Y')}")
    lines.append(f"  Station: {station_id}")
    lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("=" * 62)
    lines.append("")

    if not records:
        lines.append("  No precipitation data available for this period.")
        return "\n".join(lines)

    # Monthly summaries
    monthly: dict[str, float] = {}
    for r in records:
        month_key = r["date"][:7]  # YYYY-MM
        monthly[month_key] = monthly.get(month_key, 0) + r["precipitation_in"]

    total = sum(r["precipitation_in"] for r in records)
    rainy_days = sum(1 for r in records if r["precipitation_in"] > 0)

    lines.append("  MONTHLY TOTALS")
    lines.append("  " + "-" * 30)
    for month_key in sorted(monthly):
        dt = datetime.strptime(month_key, "%Y-%m")
        label = dt.strftime("%B %Y")
        lines.append(f"  {label:<20s}  {monthly[month_key]:6.2f} in")
    lines.append("  " + "-" * 30)
    lines.append(f"  {'Season total':<20s}  {total:6.2f} in")
    lines.append(f"  {'Days with rain':<20s}  {rainy_days:>6d}")
    lines.append("")

    # Daily detail
    lines.append("  DAILY DETAIL")
    lines.append("  " + "-" * 40)
    lines.append(f"  {'Date':<14s} {'Day':<5s} {'Precip (in)':>11s}  Bar")
    lines.append("  " + "-" * 40)

    for r in records:
        dt = datetime.strptime(r["date"], "%Y-%m-%d")
        day_name = dt.strftime("%a")
        val = r["precipitation_in"]
        bar = "#" * int(val * 10) if val > 0 else ""
        marker = f"  {r['date']}  {day_name:<5s} {val:8.2f}    {bar}"
        lines.append(marker)

    lines.append("")
    lines.append(f"  Season total: {total:.2f} inches over {len(records)} days reported")
    lines.append("")
    return "\n".join(lines)


def output_csv(records: list[dict]) -> str:
    """Return records as CSV text."""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["date", "precipitation_in"])
    writer.writeheader()
    writer.writerows(records)
    return buf.getvalue()


# ---------------------------------------------------------------------------
# HTML rendering (mobile-first, self-contained — used by build_site.py)
# ---------------------------------------------------------------------------

_HTML_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-text-size-adjust: 100%; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
  background: #f4f7fa;
  color: #1a2733;
  line-height: 1.4;
  padding: 16px 16px 48px;
  max-width: 480px;
  margin: 0 auto;
}
header { margin-bottom: 16px; }
h1 { font-size: 20px; font-weight: 600; margin-bottom: 4px; }
.subtitle { font-size: 13px; color: #6a7785; }
.selector {
  display: flex;
  gap: 4px;
  background: #e3e9f0;
  border-radius: 12px;
  padding: 4px;
  margin-bottom: 16px;
}
.src-btn {
  flex: 1 1 auto;
  min-height: 44px;
  padding: 8px 6px;
  border: none;
  background: transparent;
  color: #4a5663;
  font-size: 12px;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  font-family: inherit;
}
.src-btn.active {
  background: white;
  color: #1a2733;
  box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}
.card {
  background: white;
  border-radius: 16px;
  padding: 20px;
  margin-bottom: 12px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.hero { text-align: center; padding: 28px 20px; }
.hero .number {
  font-size: 64px;
  font-weight: 700;
  color: #2563eb;
  line-height: 1;
  letter-spacing: -2px;
}
.hero .unit { font-size: 24px; font-weight: 500; color: #6a7785; }
.hero .label { font-size: 11px; color: #6a7785; margin-top: 8px; text-transform: uppercase; letter-spacing: 0.8px; }
.hero .meta { font-size: 13px; color: #4a5663; margin-top: 12px; }
.hero .note { font-size: 11px; color: #8a96a3; margin-top: 8px; font-style: italic; }
.section-title {
  font-size: 11px; font-weight: 600; color: #6a7785;
  text-transform: uppercase; letter-spacing: 0.8px;
  margin-bottom: 12px;
}
.recent { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }
.recent .date { font-size: 14px; color: #4a5663; }
.recent .amount { font-size: 28px; font-weight: 600; color: #2563eb; white-space: nowrap; }
.recent .amount .unit { font-size: 14px; color: #6a7785; font-weight: 400; }
.monthly-bars { display: flex; align-items: flex-end; gap: 6px; height: 140px; }
.monthly-bars .bar {
  flex: 1 1 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  height: 100%;
}
.monthly-bars .bar .month-val {
  font-size: 10px; color: #1a2733; font-weight: 600;
  margin-bottom: 2px;
}
.monthly-bars .bar .fill-wrap {
  flex: 1 1 auto;
  width: 100%;
  display: flex;
  align-items: flex-end;
  gap: 3px;
}
.monthly-bars .bar .fill {
  flex: 1 1 0;
  background: linear-gradient(180deg, #60a5fa 0%, #2563eb 100%);
  border-radius: 4px 4px 0 0;
  min-height: 1px;
}
.monthly-bars .bar .fill.prior-fill { opacity: 0.35; }
.monthly-bars .bar .month-label {
  font-size: 10px; color: #6a7785;
  margin-top: 4px;
}
.section-title .note-inline {
  text-transform: none;
  font-weight: 400;
  color: #8a96a3;
  letter-spacing: normal;
}
.daily-strip {
  display: flex;
  align-items: flex-end;
  gap: 2px;
  height: 60px;
}
.daily-strip .day {
  flex: 1 1 0;
  background: #e3e9f0;
  border-radius: 1px;
  min-height: 2px;
}
.daily-strip .day.rain { background: linear-gradient(180deg, #60a5fa 0%, #2563eb 100%); }
/* PA estimate days that fell back to San Jose alone (xian's pick B, step 2). */
.daily-strip .day.sj-only { opacity: 0.55; }
.daily-strip .day.rain.sj-only {
  background: repeating-linear-gradient(135deg, #60a5fa 0 3px, #bfdbfe 3px 6px);
}
/* Tap-for-value (xian, 12-01: "all bar charts should show the value of each
   bar, perhaps on tap"). Each day is a full-height column so short dry bars
   are still easy to tap. */
.daily-strip .col {
  flex: 1 1 0; height: 100%;
  display: flex; align-items: flex-end;
  cursor: pointer; -webkit-tap-highlight-color: transparent;
}
.daily-strip .col .day { width: 100%; }
.daily-strip .col.sel .day { box-shadow: 0 0 0 2px #1a2733; }
.monthly-bars .bar[data-readout] { cursor: pointer; -webkit-tap-highlight-color: transparent; }
.monthly-bars .bar.sel .month-label { color: #1a2733; font-weight: 700; }
.readout { font-size: 12px; color: #1a2733; margin-top: 8px; min-height: 16px; }
/* Time-frame selector for the daily strips (xian's pick C, 2026-12-01). */
.frame-btns { display: flex; justify-content: flex-end; gap: 4px; margin-bottom: 4px; }
.frame-btn {
  font: inherit; font-size: 11px; padding: 3px 10px; border-radius: 10px;
  border: 1px solid #d5dde6; background: #fff; color: #6a7785; cursor: pointer;
}
.frame-btn.on { background: #1a2733; color: #fff; border-color: #1a2733; }
.frame-panel { display: none; }
.frame-panel.on { display: block; }
.daily-strip { touch-action: pan-y; }
.daily-strip.n30 { gap: 1px; }
.daily-strip.n90 { gap: 0.5px; }
.readout.hint { color: #8a96a3; }
.daily-strip-labels {
  display: flex; justify-content: space-between;
  font-size: 10px; color: #6a7785; margin-top: 6px;
}
.strip-row { display: flex; align-items: stretch; gap: 8px; }
.strip-row .daily-strip { flex: 1 1 auto; }
.strip-axis {
  flex: 0 0 auto;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  font-size: 10px;
  color: #6a7785;
  text-align: right;
  white-space: nowrap;
}
.source-section { display: none; }
.source-section.active { display: block; }
.metric-selector {
  display: flex;
  gap: 4px;
  background: #e3e9f0;
  border-radius: 12px;
  padding: 4px;
  margin-bottom: 8px;
}
.metric-btn {
  flex: 1 1 auto;
  min-height: 44px;
  padding: 8px 6px;
  border: none;
  background: transparent;
  color: #4a5663;
  font-size: 13px;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  font-family: inherit;
}
.metric-btn.active {
  background: white;
  color: #1a2733;
  box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}
.temp-hero .number, .temp-hero .amount { color: #ea580c; }
.temp-section .recent .amount { color: #ea580c; }
.fill.temp-fill { background: linear-gradient(180deg, #fdba74 0%, #ea580c 100%); }
.day.temp { background: linear-gradient(180deg, #fdba74 0%, #ea580c 100%); }
.hero .meta.live-updating { animation: live-pulse 1.4s ease-in-out infinite; }
.hero .meta .live-fail { color: #b45309; }
@keyframes live-pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
footer {
  margin-top: 24px;
  font-size: 11px;
  color: #8a96a3;
  text-align: center;
  line-height: 1.6;
}
footer a { color: #4a5663; text-decoration: none; border-bottom: 1px solid #c8d2dc; }
footer a:hover { color: #2563eb; border-bottom-color: #2563eb; }
"""

_HTML_JS = """
let activeMetric = 'rain';
let activeSource = document.querySelector('.src-btn.active')
  ? document.querySelector('.src-btn.active').dataset.source
  : null;

function updateSections() {
  document.querySelectorAll('.source-section').forEach(s => {
    s.classList.toggle(
      'active',
      s.dataset.metric === activeMetric && s.dataset.source === activeSource
    );
  });
}

document.querySelectorAll('.metric-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    activeMetric = btn.dataset.metric;
    document.querySelectorAll('.metric-btn').forEach(b => {
      b.classList.toggle('active', b === btn);
    });
    updateSections();
  });
});

// Tap (or click) any bar with data-readout to show its value in its card.
function showReadout(bar) {
  const card = bar.closest('.card');
  const out = card && card.querySelector('.readout');
  if (!out) return;
  card.querySelectorAll('[data-readout].sel').forEach(b => b.classList.remove('sel'));
  bar.classList.add('sel');
  out.textContent = bar.dataset.readout;
  out.classList.remove('hint');
}
document.addEventListener('click', e => {
  const bar = e.target.closest('[data-readout]');
  if (bar) showReadout(bar);
});
// Slide a finger (or mouse, with the button down) across a daily strip to scrub
// through values; useful at 90 days, where bars are thin.
document.querySelectorAll('.daily-strip').forEach(strip => {
  let down = false;
  const scrub = e => {
    const el = document.elementFromPoint(e.clientX, e.clientY);
    const col = el && el.closest('.col');
    if (col && strip.contains(col)) showReadout(col);
  };
  strip.addEventListener('pointerdown', e => { down = true; scrub(e); });
  strip.addEventListener('pointermove', e => { if (down) scrub(e); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(t =>
    strip.addEventListener(t, () => { down = false; }));
});

// Time frame for the daily strips, shared by every card and remembered.
let activeFrame = '14';
try { activeFrame = localStorage.getItem('frame') || '14'; } catch (e) {}
function applyFrame() {
  if (!document.querySelector('.frame-panel[data-frame="' + activeFrame + '"]')) activeFrame = '14';
  document.querySelectorAll('.frame-panel').forEach(p =>
    p.classList.toggle('on', p.dataset.frame === activeFrame));
  document.querySelectorAll('.frame-btn').forEach(b =>
    b.classList.toggle('on', b.dataset.frame === activeFrame));
  document.querySelectorAll('.strip-card').forEach(card => {
    card.querySelectorAll('.sel').forEach(b => b.classList.remove('sel'));
    const out = card.querySelector('.readout');
    if (out) { out.textContent = 'Tap or slide across the bars to see values'; out.classList.add('hint'); }
  });
}
document.querySelectorAll('.frame-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    activeFrame = btn.dataset.frame;
    try { localStorage.setItem('frame', activeFrame); } catch (e) {}
    applyFrame();
  });
});
applyFrame();

document.querySelectorAll('.src-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    activeSource = btn.dataset.source;
    document.querySelectorAll('.src-btn').forEach(b => {
      b.classList.toggle('active', b.dataset.source === activeSource);
    });
    updateSections();
  });
});

// Live current-temperature refresh (ratified 2026-10-15: "the hero is the
// current temperature"). Each .temp-hero[data-live-icao] was seeded at
// build time with a real NWS observation; this re-fetches the same free,
// CORS-enabled endpoint (api.weather.gov) on an interval so the hero
// stays live between daily builds. A fetch failure (offline, NWS hiccup)
// leaves the last-known number and timestamp displayed, with a small
// note — never a blank or broken hero. Refreshes every source's hero
// regardless of which one is currently shown, so switching the selector
// never shows stale data mid-session.
// Folds a fresh live reading into the "high/low so far today" card so it
// can't show a high or low that's already been beaten by the current
// reading (caught by xian 2026-10-15: hero showing 81° while the today
// card still said "73° high"). Only applies when that card is actually
// showing *today's* envelope (data-today-is-live-day, set at build time)
// — a source whose daily fetch hasn't posted today's row yet would
// otherwise get a live reading wrongly folded into a previous day's card.
function foldIntoTodayCard(hero, tempF) {
  const section = hero.closest('.source-section');
  const todayRow = section && section.querySelector('[data-today-is-live-day="1"]');
  if (!todayRow) return;
  const highEl = todayRow.querySelector('[data-today-high]');
  const lowEl = todayRow.querySelector('[data-today-low]');
  if (highEl) {
    const cur = parseFloat(highEl.textContent);
    const next = Number.isNaN(cur) ? tempF : Math.max(cur, tempF);
    highEl.innerHTML = `${Math.round(next)}°<span class="unit"> high</span>`;
  }
  if (lowEl) {
    const cur = parseFloat(lowEl.textContent);
    const next = Number.isNaN(cur) ? tempF : Math.min(cur, tempF);
    lowEl.innerHTML = `${Math.round(next)}°<span class="unit"> low</span>`;
  }
}

function fetchLiveTemp(hero, isRetry) {
  const icao = hero.dataset.liveIcao;
  if (!icao) return;
  const numberEl = hero.querySelector('[data-live-number]');
  const metaEl = hero.querySelector('[data-live-meta]');
  metaEl.classList.add('live-updating');
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 12000);
  fetch(`https://api.weather.gov/stations/${icao}/observations/latest`, {
    headers: { Accept: 'application/geo+json' },
    signal: controller.signal,
    // NWS sets Cache-Control: max-age based on time until *that station's*
    // next expected observation, which varies station-to-station and can
    // run well past our poll interval — without this, the browser's HTTP
    // cache can keep serving one station's stale response for far longer
    // than the others (caught by xian 2026-10-15: SFO stuck while Palo
    // Alto and San Jose kept updating). We poll on our own schedule, so
    // always hit the network.
    cache: 'no-store',
  })
    .then(r => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return r.json();
    })
    .then(data => {
      const props = data && data.properties;
      const tempC = props && props.temperature ? props.temperature.value : null;
      const ts = props ? props.timestamp : null;
      if (tempC === null || tempC === undefined || !ts) throw new Error('no reading in response');
      const tempF = tempC * 9 / 5 + 32;
      const observed = new Date(ts);
      const timeStr = observed.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
      numberEl.textContent = Math.round(tempF);
      // A fetch can succeed yet still hand back an old reading if the
      // station itself has stopped reporting (KPAO, 2026-10-19: stuck 8+
      // hours while other stations kept updating). Flag that the same way
      // as a fetch failure instead of presenting stale data as current.
      const ageMs = Date.now() - observed.getTime();
      metaEl.innerHTML = ageMs > 90 * 60 * 1000
        ? `Live as of ${timeStr} <span class="live-fail">(no newer reading)</span>`
        : `Live as of ${timeStr}`;
      foldIntoTodayCard(hero, tempF);
    })
    .catch(err => {
      // Logged (not just swallowed) so a repeat of this is diagnosable
      // from the browser console next time, instead of a silent guess.
      console.error(`[weather] live fetch failed for ${icao}${isRetry ? ' (retry)' : ''}:`, err);
      if (!isRetry) {
        // One quick retry rather than waiting out the full 10-minute poll
        // interval — most failures this catches are transient.
        setTimeout(() => fetchLiveTemp(hero, true), 15000);
        return;
      }
      if (!metaEl.querySelector('.live-fail')) {
        metaEl.innerHTML += ' <span class="live-fail">(live update failed, retrying)</span>';
      }
    })
    .finally(() => {
      clearTimeout(timeout);
      metaEl.classList.remove('live-updating');
    });
}

function refreshAllLiveTemps() {
  // Staggered rather than fired all at once — reduces simultaneous
  // cross-origin connection contention on a slow/cellular link, a
  // plausible factor in the SFO-specific failures xian saw (the NWS API
  // itself answered every request cleanly when checked directly).
  document.querySelectorAll('.temp-hero[data-live-icao]').forEach((hero, i) => {
    setTimeout(() => fetchLiveTemp(hero, false), i * 300);
  });
}

if (document.querySelector('.temp-hero[data-live-icao]')) {
  setTimeout(refreshAllLiveTemps, 1000);
  setInterval(() => {
    if (document.visibilityState === 'visible') refreshAllLiveTemps();
  }, 10 * 60 * 1000);
}
"""


def _compute_summary(records: list[dict], today: date) -> dict:
    """Compute season summary stats from a list of daily records."""
    total = sum(r["precipitation_in"] for r in records)
    rainy_days = sum(1 for r in records if r["precipitation_in"] > 0)
    monthly: dict[str, float] = {}
    for r in records:
        key = r["date"][:7]  # YYYY-MM
        monthly[key] = monthly.get(key, 0) + r["precipitation_in"]
    last_rain: Optional[dict] = None
    for r in reversed(records):
        if r["precipitation_in"] > 0:
            last_rain = r
            break
    days_since_rain: Optional[int] = None
    if last_rain:
        last_dt = datetime.strptime(last_rain["date"], "%Y-%m-%d").date()
        days_since_rain = (today - last_dt).days
    return {
        "total": total,
        "rainy_days": rainy_days,
        "monthly": monthly,
        "last_rain": last_rain,
        "days_since_rain": days_since_rain,
    }


def _iter_season_months(season_start: date, today: date) -> list[str]:
    """Return YYYY-MM strings for every month in the season range."""
    months: list[str] = []
    cur = season_start.replace(day=1)
    while cur <= today:
        months.append(cur.strftime("%Y-%m"))
        if cur.month == 12:
            cur = cur.replace(year=cur.year + 1, month=1)
        else:
            cur = cur.replace(month=cur.month + 1)
    return months


def _prior_season_month_key(month_key: str) -> str:
    """Map a current-season "YYYY-MM" to the same seasonal position one season back.

    Both this season and last season share the same year-shift pattern
    relative to their own Oct 1 start, so subtracting 1 from the calendar
    year always lands on the equivalent month, whether it's in the Oct-Dec
    or Jan-Sep half of the season.
    """
    y, m = month_key.split("-")
    return f"{int(y) - 1:04d}-{m}"


def _render_monthly_bars(months: list[str], current: dict[str, float],
                          prior: dict[str, float], value_fmt, fill_cls: str = "fill",
                          unit: str = "") -> tuple[str, bool]:
    """Render monthly bar HTML with an optional faint prior-season overlay.

    `current`/`prior` map "YYYY-MM" -> value (prior keyed by its own real
    calendar months). Returns (bars_html, has_prior) so callers can caption
    the section only when there's an actual comparison to show.
    """
    prior_vals = [pv for m in months
                  if (pv := prior.get(_prior_season_month_key(m))) is not None]
    current_vals = [v for m in months if (v := current.get(m)) is not None]
    max_val = max([*current_vals, *prior_vals], default=0) or 1
    has_prior = bool(prior_vals)

    bars_html = ""
    for m in months:
        v = current.get(m)
        height_pct = ((v or 0) / max_val * 100) if max_val > 0 else 0
        label = datetime.strptime(m, "%Y-%m").strftime("%b")
        pv = prior.get(_prior_season_month_key(m))
        prior_bar = ""
        if pv is not None:
            prior_pct = (pv / max_val * 100) if max_val > 0 else 0
            prior_bar = f'<div class="{fill_cls} prior-fill" style="height: {prior_pct:.0f}%"></div>'
        month_name = datetime.strptime(m, "%Y-%m").strftime("%B")
        readout = f"{month_name}: {value_fmt(v)}{unit}" if v is not None else f"{month_name}: no data"
        if pv is not None:
            readout += f" · last season {value_fmt(pv)}{unit}"
        bars_html += (
            f'<div class="bar" data-readout="{html.escape(readout)}">'
            f'<div class="month-val">{value_fmt(v)}</div>'
            '<div class="fill-wrap">'
            f'{prior_bar}'
            f'<div class="{fill_cls}" style="height: {height_pct:.0f}%"></div>'
            '</div>'
            f'<div class="month-label">{label}</div>'
            '</div>'
        )
    return bars_html, has_prior


# Time frames for the daily strips (xian's pick C, 2026-12-01): 14 days is the
# default; the viewer's choice is remembered in their browser.
# "season" is the whole season as weekly bars (step 2 of pick C): a full
# season of daily bars is too thin on a phone.
STRIP_FRAMES = [14, 30, 90, "season"]
DEFAULT_FRAME = 14
FRAME_LABELS = {14: "14d", 30: "30d", 90: "90d", "season": "Season"}


def _fmt_day(d: str) -> str:
    return datetime.strptime(d, "%Y-%m-%d").strftime("%a %b %-d")


def _strip_labels(recs: list[dict]) -> str:
    if not recs:
        return ""
    first = datetime.strptime(recs[0]["date"], "%Y-%m-%d").strftime("%b %-d")
    last = datetime.strptime(recs[-1]["date"], "%Y-%m-%d").strftime("%b %-d")
    return f'<div class="daily-strip-labels"><span>{first}</span><span>{last}</span></div>'


def _rain_strip(recs: list[dict], sj_only_set: set,
                unreported_set: set = frozenset()) -> tuple[str, str, str]:
    """(bars, axis, date labels) for a daily rain strip."""
    max_day = max((r["precipitation_in"] for r in recs), default=0)
    bars = ""
    for r in recs:
        v = r["precipitation_in"]
        if v > 0 and max_day > 0:
            h_pct = max(10, v / max_day * 100)
            cls = " rain"
        else:
            h_pct = 8
            cls = ""
        title = ""
        readout = f'{_fmt_day(r["date"])}: {v:.2f} in'
        if r["date"] in sj_only_set:
            cls += " sj-only"
            # Permanent gap vs. not-yet-published (pick A, 2026-12-12).
            why = ("Redwood City didn't report this day" if r["date"] in unreported_set
                   else "Redwood City pending")
            title = f' title="San Jose only — {why}"'
            readout += " (San Jose only)"
        bars += (f'<div class="col" data-readout="{html.escape(readout)}">'
                 f'<div class="day{cls}"{title} style="height: {h_pct:.0f}%"></div></div>')
    axis = ""
    if recs:
        top_val = f'{max_day:.2f}"' if max_day > 0 else '0"'
        axis = f'<div class="strip-axis"><span>{top_val}</span><span>0"</span></div>'
    return bars, axis, _strip_labels(recs)


def _temp_strip(recs: list[dict]) -> tuple[str, str, str]:
    """(bars, axis, date labels) for a daily-high strip."""
    highs = [r["tmax_f"] for r in recs]
    max_day, min_day = max(highs, default=0), min(highs, default=0)
    span = (max_day - min_day) or 1
    bars = ""
    for r in recs:
        h_pct = max(10, (r["tmax_f"] - min_day) / span * 100)
        readout = f'{_fmt_day(r["date"])}: high {r["tmax_f"]:.0f}°F'
        if r.get("tmin_f") is not None:
            readout += f', low {r["tmin_f"]:.0f}°F'
        bars += (f'<div class="col" data-readout="{html.escape(readout)}">'
                 f'<div class="day temp" style="height: {h_pct:.0f}%"></div></div>')
    axis = (f'<div class="strip-axis"><span>{max_day:.0f}°</span><span>{min_day:.0f}°</span></div>'
            if recs else "")
    return bars, axis, _strip_labels(recs)


def _frame_title(n: int, recs: list[dict], season_start: date, suffix: str = "") -> str:
    """'Last N days', or 'Since Oct 1 (season start)' when the season is shorter.

    Daily records only cover the current season, so early on a 90-day frame
    can't reach back 90 days; say so rather than mislabel it.
    """
    if len(recs) < n and recs and recs[0]["date"] <= season_start.isoformat():
        return f"Since {season_start.strftime('%b %-d')} (season start){suffix}"
    return f"Last {n} days{suffix}"


def _weeks(records: list[dict], season_start: date, today: date) -> list[tuple[date, date, list[dict]]]:
    """7-day blocks from season start: [(first day, last day, records), ...]."""
    if not records:
        return []
    n_weeks = (today - season_start).days // 7 + 1
    out = []
    for i in range(n_weeks):
        start = season_start + timedelta(days=7 * i)
        end = min(start + timedelta(days=6), today)
        recs = [r for r in records if start.isoformat() <= r["date"] <= end.isoformat()]
        out.append((start, end, recs))
    return out


def _week_label(start: date, end: date) -> str:
    if start == end:
        return start.strftime("%b %-d")
    if start.month == end.month:
        return f"{start.strftime('%b %-d')}–{end.day}"
    return f"{start.strftime('%b %-d')}–{end.strftime('%b %-d')}"


def _week_labels(weeks) -> str:
    if not weeks:
        return ""
    return ('<div class="daily-strip-labels">'
            f'<span>{weeks[0][0].strftime("%b %-d")}</span>'
            f'<span>{weeks[-1][0].strftime("%b %-d")}</span></div>')


def _rain_week_strip(records: list[dict], sj_only_set: set, season_start: date,
                     today: date) -> tuple[str, str, str, bool]:
    """(bars, axis, labels, any_hatched) for weekly rain totals over the season."""
    weeks = _weeks(records, season_start, today)
    totals = [sum(r["precipitation_in"] for r in recs) for _, _, recs in weeks]
    top = max(totals, default=0)
    bars, any_sj = "", False
    for (start, end, recs), v in zip(weeks, totals):
        cls = " rain" if v > 0 and top > 0 else ""
        h_pct = max(10, v / top * 100) if cls else 8
        days = (end - start).days + 1
        readout = f"{_week_label(start, end)}: {v:.2f} in"
        if len(recs) < days:
            readout += f" ({len(recs)} of {days} days reported)"
        if any(r["date"] in sj_only_set for r in recs):
            cls += " sj-only"
            any_sj = True
            readout += " (includes San Jose-only days)"
        bars += (f'<div class="col" data-readout="{html.escape(readout)}">'
                 f'<div class="day{cls}" style="height: {h_pct:.0f}%"></div></div>')
    axis = ""
    if weeks:
        top_val = f'{top:.2f}"' if top > 0 else '0"'
        axis = f'<div class="strip-axis"><span>{top_val}</span><span>0"</span></div>'
    return bars, axis, _week_labels(weeks), any_sj


def _temp_week_strip(records: list[dict], season_start: date,
                     today: date) -> tuple[str, str, str]:
    """(bars, axis, labels) for weekly average highs over the season."""
    weeks = [(a, b, [r for r in recs if r.get("tmax_f") is not None])
             for a, b, recs in _weeks(records, season_start, today)]
    weeks = [w for w in weeks if w[2]]
    avgs = [sum(r["tmax_f"] for r in recs) / len(recs) for _, _, recs in weeks]
    hi, lo = max(avgs, default=0), min(avgs, default=0)
    span = (hi - lo) or 1
    bars = ""
    for (start, end, recs), v in zip(weeks, avgs):
        h_pct = max(10, (v - lo) / span * 100)
        readout = f"{_week_label(start, end)}: avg high {v:.0f}°F"
        days = (end - start).days + 1
        if len(recs) < days:
            readout += f" ({len(recs)} of {days} days reported)"
        bars += (f'<div class="col" data-readout="{html.escape(readout)}">'
                 f'<div class="day temp" style="height: {h_pct:.0f}%"></div></div>')
    axis = (f'<div class="strip-axis"><span>{hi:.0f}°</span><span>{lo:.0f}°</span></div>'
            if weeks else "")
    return bars, axis, _week_labels(weeks)


def _strip_panel(frame, title: str, bars: str, axis: str, labels: str) -> str:
    on = " on" if frame == DEFAULT_FRAME else ""
    return (
        f'<div class="frame-panel{on}" data-frame="{frame}">'
        f'<div class="section-title">{title}</div>'
        '<div class="strip-row">'
        f'{axis}'
        f'<div class="daily-strip n{frame}">{bars}</div>'
        '</div>'
        f'{labels}'
        '</div>'
    )


def _strip_card(panels: list[str]) -> str:
    btns = "".join(
        f'<button class="frame-btn{" on" if f == DEFAULT_FRAME else ""}" data-frame="{f}">'
        f'{FRAME_LABELS[f]}</button>' for f in STRIP_FRAMES
    )
    return (
        '<div class="card strip-card">'
        f'<div class="frame-btns">{btns}</div>'
        f'{"".join(panels)}'
        '<div class="readout hint">Tap or slide across the bars to see values</div>'
        '</div>'
    )


def _date_list(dates: list[str]) -> str:
    """'Nov 13, 15, 16' — month named once per run of same-month dates."""
    parts, month = [], None
    for d in dates:
        dt = datetime.strptime(d, "%Y-%m-%d").date()
        m = dt.strftime("%b")
        parts.append(f"{m} {dt.day}" if m != month else str(dt.day))
        month = m
    return ", ".join(parts)


def _render_source_section(source: dict, season_start: date, today: date,
                            is_default: bool) -> str:
    """Render one <section> for a single source/station."""
    summary = _compute_summary(source["records"], today)
    active_cls = " active" if is_default else ""
    total = summary["total"]
    rainy = summary["rainy_days"]
    rainy_lbl = "day" if rainy == 1 else "days"
    note = source.get("note", "")
    note_html = f'<div class="note">{note}</div>' if note else ""

    # Archival lag: Redwood City's IEM gap-fill stops at its first unreported
    # day, so NCEI's archival delay can still leave `records` several days behind
    # `today` with no way to tell a real reporting gap from an actual dry
    # spell (Pard's 10-22 catch; xian's yes, 2026-11-03: label it the same
    # way as the live-temp stale flag rather than let it read as "no rain").
    # Written generically against the records themselves, not keyed to a
    # source name, so it would also flag San Jose/SFO if their IEM gap-fill
    # ever stopped keeping up.
    staleness_html = ""
    if source["records"]:
        latest_date = datetime.strptime(source["records"][-1]["date"], "%Y-%m-%d").date()
        if latest_date < today:
            as_of_str = latest_date.strftime("%b %-d")
            staleness_html = f' <span class="live-fail">(as of {as_of_str} — archival lag)</span>'

    # Estimate fallback: on days Redwood City hasn't reported, the PA estimate
    # is San Jose alone. Say so (xian's pick B, step 1, 2026-11-26). Days NCEI
    # has published past are "didn't report"; later ones are "pending; will
    # revise" (xian's pick A, 2026-12-12). Only the estimate source carries
    # `sj_only_dates`.
    fallback_html = ""
    sj_only = source.get("sj_only_dates") or []
    gone = set(source.get("sj_only_unreported") or [])
    pending = [d for d in sj_only if d not in gone]
    if gone:
        fallback_html += (
            f'<div class="meta"><span class="live-fail">San Jose only on '
            f'{_date_list(sorted(gone))} — Redwood City didn\'t report those days'
            '</span></div>'
        )
    if pending:
        first = datetime.strptime(pending[0], "%Y-%m-%d").date()
        span = (datetime.strptime(pending[-1], "%Y-%m-%d").date() - first).days + 1
        since = first.strftime("%b %-d")
        which = (f"San Jose only since {since}" if len(pending) == span
                 else f"San Jose only on {len(pending)} days since {since}")
        fallback_html += (
            f'<div class="meta"><span class="live-fail">{which} — '
            'Redwood City data pending; will revise</span></div>'
        )

    # A station's own skipped days (xian's pick A, 2026-12-12): without this the
    # season total silently reads as if those days were dry.
    unreported = source.get("unreported_dates") or []
    if unreported:
        fallback_html += (
            f'<div class="meta"><span class="live-fail">No report on '
            f'{_date_list(unreported)}; season total excludes them</span></div>'
        )

    # Recent rain card
    last_rain = summary["last_rain"]
    if last_rain:
        last_dt = datetime.strptime(last_rain["date"], "%Y-%m-%d")
        days_since = summary["days_since_rain"]
        if days_since == 0:
            ago_lbl = "today"
        elif days_since == 1:
            ago_lbl = "yesterday"
        else:
            ago_lbl = f"{days_since} days ago"
        recent_html = (
            '<div class="section-title">Most recent rain</div>'
            '<div class="recent">'
            f'<div class="date">{last_dt.strftime("%a %b %-d")} · {ago_lbl}</div>'
            f'<div class="amount">{last_rain["precipitation_in"]:.2f}<span class="unit"> in</span></div>'
            '</div>'
        )
    else:
        recent_html = (
            '<div class="section-title">Most recent rain</div>'
            '<div class="recent"><div class="date">No rain recorded this season</div></div>'
        )

    # Monthly bars, with a faint prior-season overlay when history/ has one.
    monthly = summary["monthly"]
    months = _iter_season_months(season_start, today)
    prior_monthly = source.get("prior_monthly") or {}
    bars_html, has_prior = _render_monthly_bars(
        months, monthly, prior_monthly, lambda v: f"{(v or 0):.1f}", unit=" in")
    monthly_note = ' <span class="note-inline">— faint = last season</span>' if has_prior else ""

    # Daily strip, one panel per time frame (xian's pick C, 2026-12-01).
    sj_only_set = set(sj_only)
    panels = []
    for n in STRIP_FRAMES:
        if n == "season":
            strip_html, axis_html, labels, any_sj = _rain_week_strip(
                source["records"], sj_only_set, season_start, today)
            key = (' <span class="note-inline">— hatched = includes San Jose only</span>'
                   if any_sj else "")
            panels.append(_strip_panel(n, f"Whole season — weekly totals{key}",
                                       strip_html, axis_html, labels))
            continue
        recs = source["records"][-n:]
        strip_html, axis_html, labels = _rain_strip(
            recs, sj_only_set, set(source.get("sj_only_unreported") or ()))
        # Key for the hatched bars (xian's yes, 2026-12-01), only when shown.
        key = (' <span class="note-inline">— hatched = San Jose only</span>'
               if any(r["date"] in sj_only_set for r in recs) else "")
        panels.append(_strip_panel(n, _frame_title(n, recs, season_start, key),
                                   strip_html, axis_html, labels))
    strip_card_html = _strip_card(panels)

    return (
        f'<section class="source-section{active_cls}" data-metric="rain" data-source="{source["key"]}">'
        '<div class="card hero">'
        f'<div><span class="number">{total:.2f}</span><span class="unit"> in</span></div>'
        '<div class="label">Season total</div>'
        f'<div class="meta">{rainy} {rainy_lbl} with rain · since {season_start.strftime("%b %-d, %Y")}{staleness_html}</div>'
        f'{fallback_html}'
        f'{note_html}'
        '</div>'
        f'<div class="card">{recent_html}</div>'
        '<div class="card">'
        f'<div class="section-title">Monthly totals (in){monthly_note}</div>'
        f'<div class="monthly-bars">{bars_html}</div>'
        f'<div class="readout hint">Tap a bar to see its value</div>'
        '</div>'
        f'{strip_card_html}'
        '</section>'
    )


def _compute_temp_summary(records: list[dict], today: date) -> dict:
    """Compute season summary stats from a list of daily high/low records."""
    highs = [r["tmax_f"] for r in records if r.get("tmax_f") is not None]
    lows = [r["tmin_f"] for r in records if r.get("tmin_f") is not None]
    avg_high = sum(highs) / len(highs) if highs else None
    avg_low = sum(lows) / len(lows) if lows else None

    monthly_highs: dict[str, list[float]] = {}
    for r in records:
        if r.get("tmax_f") is None:
            continue
        key = r["date"][:7]  # YYYY-MM
        monthly_highs.setdefault(key, []).append(r["tmax_f"])
    monthly_avg_high = {k: sum(v) / len(v) for k, v in monthly_highs.items()}

    latest: Optional[dict] = None
    for r in reversed(records):
        if r.get("tmax_f") is not None or r.get("tmin_f") is not None:
            latest = r
            break

    return {
        "avg_high": avg_high,
        "avg_low": avg_low,
        "monthly_avg_high": monthly_avg_high,
        "latest": latest,
    }


def _render_temp_section(source: dict, season_start: date, today: date,
                          is_default: bool, generated_at: datetime) -> str:
    """Render one <section> for a single source/station's temperature."""
    summary = _compute_temp_summary(source["records"], today)
    active_cls = " active" if is_default else ""
    note = source.get("note", "")
    note_html = f'<div class="note">{note}</div>' if note else ""

    avg_high = summary["avg_high"]
    avg_low = summary["avg_low"]
    avg_high_str = f"{avg_high:.0f}°" if avg_high is not None else "–"
    avg_low_str = f"{avg_low:.0f}°" if avg_low is not None else "–"

    # Today's high/low so far — was the hero (ratified 2026-09-27), now
    # demoted to its own "at a glance" card (ratified 2026-10-15: the hero
    # became the live current reading below). Kept honestly labeled per the
    # same bug Pard caught 2026-09-30 (a partial number must say it's partial).
    latest = summary["latest"]
    days_since: Optional[int] = None
    today_label = "Daily high"
    if latest:
        latest_dt = datetime.strptime(latest["date"], "%Y-%m-%d")
        days_since = (today - latest_dt.date()).days
        hi_str = f'{latest["tmax_f"]:.0f}' if latest.get("tmax_f") is not None else "–"
        lo_str = f'{latest["tmin_f"]:.0f}' if latest.get("tmin_f") is not None else "–"
        if days_since == 0:
            today_label = "High / low so far today"
        elif days_since == 1:
            today_label = "Yesterday's high / low (final)"
        else:
            today_label = f'High / low, {days_since} days ago (final)'
    else:
        hi_str = "–"
        lo_str = "–"
        today_label = "No temperature data recorded this season"

    # "At a glance" card: today's high/low (or most recent final day's),
    # always shown regardless of whether a live reading exists — ratified
    # 2026-10-15 per xian's build-cadence answer. `data-today-is-live-day`
    # (only "1" when this card is actually showing *today*, not a
    # fallback day) tells the client JS it's safe to fold a fresh live
    # reading into this envelope — added same day, after xian caught the
    # hero showing a live temp past what this card's build-time high said.
    is_live_day = "1" if (latest and days_since == 0) else "0"
    today_card_html = (
        f'<div class="section-title">{today_label}</div>'
        f'<div class="recent" data-today-is-live-day="{is_live_day}">'
        f'<div class="amount" data-today-high>{hi_str}°<span class="unit"> high</span></div>'
        f'<div class="amount" data-today-low>{lo_str}°<span class="unit"> low</span></div>'
        '</div>'
    )

    # Hero: the live current reading (ratified 2026-10-15, replacing the
    # daily-high hero above). `live_reading`, when build_site.py supplied
    # one, is a real METAR observation fetched at build time from the NWS
    # API for this source's station — the "last best reading" shown
    # immediately on load. Client-side JS (see _HTML_JS) then re-fetches
    # the same free, CORS-enabled NWS endpoint on an interval and swaps
    # this number/timestamp live, no backend involved. A source with no
    # live station (Redwood City — COOP, not ASOS/METAR) or a build-time
    # fetch miss falls back to today's high-so-far above, labeled
    # accordingly — the live piece is additive, never a hard requirement.
    live_icao = source.get("live_icao")
    live_reading = source.get("live_reading")
    live_attrs = ""
    if live_reading:
        live_f = live_reading["temp_f"]
        observed_at = live_reading["observed_at"]
        observed_local = observed_at.astimezone(ZoneInfo("America/Los_Angeles"))
        observed_str = observed_local.strftime("%-I:%M %p")
        hero_number = f'{live_f:.0f}'
        hero_label_text = "Current temperature"
        hero_meta = f'Live as of {observed_str}'
        # A reading can be fetched successfully yet already old — the
        # station itself stopped reporting (KPAO, 2026-10-19: no new
        # observation for 8+ hours while PAO/SFO kept updating fine).
        # Flag it the same way as a fetch failure rather than presenting a
        # stale reading as if it were current (xian's call, 2026-10-20:
        # flag anything older than ~90 minutes).
        if generated_at.astimezone(observed_at.tzinfo) - observed_at > LIVE_READING_STALE_AFTER:
            hero_meta += ' <span class="live-fail">(no newer reading)</span>'
        live_attrs = (
            f' data-live-icao="{live_icao}"'
            f' data-live-temp-f="{live_f:.1f}"'
            f' data-live-observed="{live_reading["observed_at"].isoformat()}"'
        )
    else:
        hero_number = hi_str
        hero_label_text = today_label if not latest else (
            "High so far today" if days_since == 0 else
            "Yesterday's high (final)" if days_since == 1 else
            f'{days_since} days ago (final)'
        )
        build_time = generated_at.strftime("%-I:%M %p")
        hero_meta = (
            # The station exists; only this build's NWS fetch missed. Saying
            # "no live station" here stated a failure as an absence (12-11).
            f'As of build ({build_time}) '
            f'<span class="live-fail">(live reading unavailable)</span>' if live_icao
            else f'As of build ({build_time})'
        ) if latest else "No temperature data recorded this season"
        if live_icao:
            # Station configured but today's build-time fetch missed (NWS
            # outage, etc.) — keep the attribute so client JS still tries.
            live_attrs = f' data-live-icao="{live_icao}"'

    # Secondary card: season averages (the original hero, 2026-09-27 through
    # 2026-10-15, now demoted a second time).
    season_avg_html = (
        '<div class="section-title">Season average</div>'
        '<div class="recent">'
        '<div class="date">Avg high / avg low</div>'
        f'<div class="amount">{avg_high_str}<span class="unit"> / {avg_low_str}</span></div>'
        '</div>'
    )

    # Monthly average-high bars, with a faint prior-season overlay when
    # history/ has one.
    monthly_avg_high = summary["monthly_avg_high"]
    months = _iter_season_months(season_start, today)
    prior_monthly = source.get("prior_monthly") or {}
    bars_html, has_prior = _render_monthly_bars(
        months, monthly_avg_high, prior_monthly,
        lambda v: f"{v:.0f}" if v is not None else "–",
        fill_cls="fill temp-fill", unit="°F",
    )
    monthly_note = ' <span class="note-inline">— faint = last season</span>' if has_prior else ""

    # Daily-high strip, one panel per time frame (xian's pick C, 2026-12-01).
    panels = []
    for n in STRIP_FRAMES:
        if n == "season":
            strip_html, axis_html, labels = _temp_week_strip(source["records"], season_start, today)
            panels.append(_strip_panel(n, "Whole season — weekly avg high",
                                       strip_html, axis_html, labels))
            continue
        recs = [r for r in source["records"][-n:] if r.get("tmax_f") is not None]
        strip_html, axis_html, labels = _temp_strip(recs)
        panels.append(_strip_panel(n, _frame_title(n, recs, season_start, " — daily high"),
                                   strip_html, axis_html, labels))
    strip_card_html = _strip_card(panels)

    return (
        f'<section class="source-section temp-section{active_cls}" data-metric="temperature" data-source="{source["key"]}">'
        f'<div class="card hero temp-hero"{live_attrs}>'
        f'<div><span class="number" data-live-number="{source["key"]}">{hero_number}</span><span class="unit">°F</span></div>'
        f'<div class="label">{hero_label_text}</div>'
        f'<div class="meta" data-live-meta="{source["key"]}">{hero_meta}</div>'
        f'{note_html}'
        '</div>'
        f'<div class="card">{today_card_html}</div>'
        f'<div class="card">{season_avg_html}</div>'
        '<div class="card">'
        f'<div class="section-title">Monthly avg high (°F){monthly_note}</div>'
        f'<div class="monthly-bars">{bars_html}</div>'
        f'<div class="readout hint">Tap a bar to see its value</div>'
        '</div>'
        f'{strip_card_html}'
        '</section>'
    )


def render_html(sources: list[dict], season_start: date, season_end: date,
                generated_at: datetime,
                default_source_key: str = "palo_alto_estimate",
                temp_sources: Optional[list[dict]] = None) -> str:
    """Render a self-contained mobile-first HTML page.

    Each entry in `sources` (rain) should be a dict with keys:
        key      – stable identifier used for selector buttons
        name     – short friendly label shown in the selector
        records  – list of {date, precipitation_in} dicts
        note     – optional caption (e.g., station ID or formula)

    `temp_sources`, if given, mirrors `sources` (same keys/order) with
    records shaped {date, tmax_f, tmin_f} instead, and adds a Rain /
    Temperature toggle above the existing station selector.
    """
    if not any(s["key"] == default_source_key for s in sources):
        default_source_key = sources[0]["key"]

    selector_html = ""
    for s in sources:
        active = " active" if s["key"] == default_source_key else ""
        selector_html += (
            f'<button class="src-btn{active}" data-source="{s["key"]}">{s["name"]}</button>'
        )

    rain_sections_html = "".join(
        _render_source_section(s, season_start, season_end,
                                is_default=(s["key"] == default_source_key))
        for s in sources
    )

    metric_selector_html = ""
    temp_sections_html = ""
    if temp_sources:
        metric_selector_html = (
            '<div class="metric-selector">'
            '<button class="metric-btn active" data-metric="rain">Rain</button>'
            '<button class="metric-btn" data-metric="temperature">Temperature</button>'
            '</div>'
        )
        # Metric defaults to "rain" on load, so no temperature section starts active.
        temp_sections_html = "".join(
            _render_temp_section(s, season_start, season_end, is_default=False,
                                  generated_at=generated_at)
            for s in temp_sources
        )

    sections_html = rain_sections_html + temp_sections_html

    generated_str = generated_at.strftime("%b %-d, %Y at %-I:%M %p %Z")
    data_note = (
        "Data: NOAA NCEI + <a href=\"https://mesonet.agron.iastate.edu/\">Iowa "
        "Environmental Mesonet</a> (precipitation & temperature)"
        if temp_sources else
        "Data: NOAA NCEI + <a href=\"https://mesonet.agron.iastate.edu/\">Iowa "
        "Environmental Mesonet</a>"
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#2563eb">
<title>Palo Alto Weather</title>
<style>{_HTML_CSS}</style>
</head>
<body>
<header>
  <h1>Palo Alto Weather</h1>
  <div class="subtitle">Rain season {season_start.strftime("%b %Y")} – {season_end.strftime("%b %Y")}</div>
</header>
{metric_selector_html}
<div class="selector">{selector_html}</div>
{sections_html}
<footer>
  {data_note} · Updated {generated_str}<br>
  Stations: USC00047339 (Redwood City) · USW00023293 / SJC (San Jose) · USW00023234 / SFO<br>
  <a href="./sketches/">Eight ways to look at rain →</a>
</footer>
<script>{_HTML_JS}</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# macOS Keychain helpers
# ---------------------------------------------------------------------------

KEYCHAIN_SERVICE = "noaa-rainfall-tracker"


def _keychain_set(account: str, password: str) -> None:
    """Store a secret in the macOS Keychain (login keychain)."""
    # Delete any existing entry first (ignore errors if it doesn't exist)
    subprocess.run(
        ["security", "delete-generic-password",
         "-s", KEYCHAIN_SERVICE, "-a", account],
        capture_output=True,
    )
    result = subprocess.run(
        ["security", "add-generic-password",
         "-s", KEYCHAIN_SERVICE, "-a", account, "-w", password],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"Error storing {account} in Keychain: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)


def _keychain_get(account: str) -> Optional[str]:
    """Retrieve a secret from the macOS Keychain. Returns None if not found."""
    result = subprocess.run(
        ["security", "find-generic-password",
         "-s", KEYCHAIN_SERVICE, "-a", account, "-w"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def setup_email() -> None:
    """Interactive setup: store SMTP credentials in the macOS Keychain."""
    if platform.system() != "Darwin":
        print("Error: Keychain storage is only available on macOS.", file=sys.stderr)
        print("On other systems, use SMTP_USER / SMTP_PASS environment variables.", file=sys.stderr)
        sys.exit(1)

    print("=== NOAA Rainfall Tracker — Email Setup ===")
    print("Credentials will be stored in your macOS Keychain")
    print(f"(service: \"{KEYCHAIN_SERVICE}\")\n")

    smtp_host = input("SMTP host [smtp.gmail.com]: ").strip() or "smtp.gmail.com"
    smtp_port = input("SMTP port [587]: ").strip() or "587"
    smtp_user = input("SMTP username (email): ").strip()
    if not smtp_user:
        print("Error: username is required.", file=sys.stderr)
        sys.exit(1)
    smtp_pass = input("SMTP password (Gmail: use an App Password): ").strip()
    if not smtp_pass:
        print("Error: password is required.", file=sys.stderr)
        sys.exit(1)
    smtp_from = input(f"From address [{smtp_user}]: ").strip() or smtp_user

    _keychain_set("smtp_host", smtp_host)
    _keychain_set("smtp_port", smtp_port)
    _keychain_set("smtp_user", smtp_user)
    _keychain_set("smtp_pass", smtp_pass)
    _keychain_set("smtp_from", smtp_from)

    print(f"\nCredentials saved to Keychain (service: \"{KEYCHAIN_SERVICE}\").")
    print(f"You can now run:  python noaa_rainfall.py --email {smtp_user}")


def _get_smtp_credentials() -> dict:
    """Load SMTP credentials from Keychain (macOS) or environment variables."""
    import os

    # Try macOS Keychain first
    if platform.system() == "Darwin":
        smtp_pass = _keychain_get("smtp_pass")
        if smtp_pass:
            return {
                "smtp_host": _keychain_get("smtp_host") or "smtp.gmail.com",
                "smtp_port": int(_keychain_get("smtp_port") or "587"),
                "smtp_user": _keychain_get("smtp_user") or "",
                "smtp_pass": smtp_pass,
                "from_addr": _keychain_get("smtp_from") or _keychain_get("smtp_user") or "",
            }

    # Fall back to environment variables
    smtp_user = os.environ.get("SMTP_USER")
    smtp_pass = os.environ.get("SMTP_PASS")
    if smtp_user and smtp_pass:
        return {
            "smtp_host": os.environ.get("SMTP_HOST", "smtp.gmail.com"),
            "smtp_port": int(os.environ.get("SMTP_PORT", "587")),
            "smtp_user": smtp_user,
            "smtp_pass": smtp_pass,
            "from_addr": os.environ.get("SMTP_FROM", smtp_user),
        }

    return {}


# ---------------------------------------------------------------------------
# Email delivery
# ---------------------------------------------------------------------------

def send_email(report: str, to_addr: str, subject: Optional[str] = None) -> None:
    """Send the rainfall report via email (SMTP/TLS).

    Credentials are read from the macOS Keychain (run --setup-email first)
    or from SMTP_USER/SMTP_PASS environment variables as a fallback.
    """
    creds = _get_smtp_credentials()
    if not creds:
        print(
            "Error: no email credentials found.\n"
            "  macOS:  run  python noaa_rainfall.py --setup-email\n"
            "  Other:  set SMTP_USER and SMTP_PASS environment variables.",
            file=sys.stderr,
        )
        sys.exit(1)

    today_str = date.today().strftime("%b %d, %Y")
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject or f"Palo Alto Rainfall Update — {today_str}"
    msg["From"] = creds["from_addr"]
    msg["To"] = to_addr

    # Plain text part
    msg.attach(MIMEText(report, "plain"))

    # Simple HTML part (preformatted)
    html = (
        "<html><body>"
        f"<pre style='font-family:monospace;font-size:13px'>{report}</pre>"
        "</body></html>"
    )
    msg.attach(MIMEText(html, "html"))

    with smtplib.SMTP(creds["smtp_host"], creds["smtp_port"]) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(creds["smtp_user"], creds["smtp_pass"])
        server.sendmail(creds["from_addr"], [to_addr], msg.as_string())

    print(f"Report emailed to {to_addr}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch daily rainfall for Palo Alto from NOAA and report.",
    )
    parser.add_argument(
        "--start",
        type=str,
        default=None,
        help="Override start date (YYYY-MM-DD). Default: Oct 1 of current rain season.",
    )
    parser.add_argument(
        "--end",
        type=str,
        default=None,
        help="Override end date (YYYY-MM-DD). Default: today.",
    )
    parser.add_argument(
        "--email",
        type=str,
        default=None,
        metavar="ADDRESS",
        help="Email the report to this address (run --setup-email first).",
    )
    parser.add_argument("--json", action="store_true", help="Output raw JSON.")
    parser.add_argument("--csv", action="store_true", help="Output CSV.")
    parser.add_argument("--debug", action="store_true", help="Show raw API response.")
    parser.add_argument(
        "--station",
        type=str,
        default=None,
        metavar="ID",
        help="Use a specific GHCND station ID (e.g. USW00023293). Disables fallback.",
    )
    parser.add_argument(
        "--setup-email",
        action="store_true",
        help="Store SMTP credentials in the macOS Keychain, then exit.",
    )
    args = parser.parse_args()

    if args.setup_email:
        setup_email()
        return

    today = date.today()
    season_start = _rain_season_start(today)

    start = datetime.strptime(args.start, "%Y-%m-%d").date() if args.start else season_start
    end = datetime.strptime(args.end, "%Y-%m-%d").date() if args.end else today

    # Determine which station(s) to try
    if args.station:
        stations_to_try = [(args.station, args.station)]
    else:
        stations_to_try = list(STATIONS)

    records: list[dict] = []
    used_id = stations_to_try[0][0]
    used_name = stations_to_try[0][1]

    for sid, sname in stations_to_try:
        print(f"Fetching rainfall data for {sname} ({sid})...", file=sys.stderr)
        print(f"Period: {start} to {end}", file=sys.stderr)
        try:
            records = fetch_rainfall(start, end, station_id=sid, debug=args.debug)
        except NoaaUnavailable as exc:
            print(f"Error: {exc}", file=sys.stderr)
            sys.exit(1)
        if records:
            used_id, used_name = sid, sname
            break
        if len(stations_to_try) > 1:
            print(f"  No data from {sname}, trying next station...", file=sys.stderr)

    if args.json:
        print(json.dumps(records, indent=2))
    elif args.csv:
        print(output_csv(records), end="")
    else:
        report = format_report(records, start, end,
                               station_id=used_id, station_name=used_name)
        print(report)

        if args.email:
            send_email(report, args.email)


if __name__ == "__main__":
    main()
