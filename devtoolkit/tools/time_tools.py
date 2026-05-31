# -*- coding: utf-8 -*-
"""Time and date utility tools - timestamp, format, convert."""

import time
import datetime
import re


def current_timestamp() -> str:
    """Get current Unix timestamp."""
    now = time.time()
    return (
        f"  ⏰ Current Time Information\n"
        f"  {'─' * 40}\n"
        f"  Unix Timestamp:     {int(now)}\n"
        f"  Unix (ms):          {int(now * 1000)}\n"
        f"  ISO 8601:           {datetime.datetime.now().isoformat()}\n"
        f"  RFC 2822:           {time.strftime('%a, %d %b %Y %H:%M:%S +0000', time.gmtime())}\n"
        f"  UTC:                {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC\n"
        f"  Local:              {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"  Date:               {datetime.datetime.now().strftime('%Y-%m-%d')}\n"
        f"  Time:               {datetime.datetime.now().strftime('%H:%M:%S')}\n"
        f"  Weekday:            {datetime.datetime.now().strftime('%A')}\n"
        f"  Week Number:        {datetime.datetime.now().isocalendar()[1]}\n"
        f"  Day of Year:        {datetime.datetime.now().timetuple().tm_yday}/365"
    )


def timestamp_to_date(ts: str) -> str:
    """Convert Unix timestamp to readable date."""
    try:
        ts = ts.strip()
        # Handle milliseconds
        if len(ts) > 10:
            ts = ts[:10]
        ts_int = int(ts)
        dt_utc = datetime.datetime.utcfromtimestamp(ts_int)
        dt_local = datetime.datetime.fromtimestamp(ts_int)
        return (
            f"  📅 Timestamp: {ts_int}\n"
            f"  {'─' * 40}\n"
            f"  UTC:    {dt_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC\n"
            f"  Local:  {dt_local.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"  ISO:    {dt_utc.isoformat()}Z\n"
            f"  Relative: {_relative_time(dt_utc)}"
        )
    except (ValueError, OSError, OverflowError) as e:
        raise ValueError(f"Invalid timestamp: {e}")


def date_to_timestamp(date_str: str) -> str:
    """Convert date string to Unix timestamp."""
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%B %d, %Y",
        "%b %d, %Y",
    ]
    for fmt in formats:
        try:
            dt = datetime.datetime.strptime(date_str.strip(), fmt)
            ts = int(dt.timestamp())
            return (
                f"  📅 Date: {date_str}\n"
                f"  {'─' * 40}\n"
                f"  Unix Timestamp: {ts}\n"
                f"  Unix (ms):      {ts * 1000}\n"
                f"  ISO 8601:       {dt.isoformat()}"
            )
        except ValueError:
            continue
    raise ValueError(f"Cannot parse date: {date_str}. Try formats like: 2025-01-15, 2025-01-15 14:30:00")


def date_diff(date1: str, date2: str) -> str:
    """Calculate difference between two dates."""
    try:
        d1 = datetime.datetime.strptime(date1.strip(), "%Y-%m-%d")
        d2 = datetime.datetime.strptime(date2.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Use format: YYYY-MM-DD")

    diff = abs((d2 - d1).days)
    years = diff // 365
    months = (diff % 365) // 30
    days = diff % 30
    weeks = diff // 7

    return (
        f"  📅 Date Difference\n"
        f"  {'─' * 40}\n"
        f"  From: {d1.strftime('%Y-%m-%d (%A)')}\n"
        f"  To:   {d2.strftime('%Y-%m-%d (%A)')}\n"
        f"  {'─' * 40}\n"
        f"  Total days:    {diff:,}\n"
        f"  Total weeks:   {weeks:,}\n"
        f"  Approx: {years}y {months}m {days}d"
    )


def countdown(target_date: str) -> str:
    """Calculate countdown to a target date."""
    try:
        target = datetime.datetime.strptime(target_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Use format: YYYY-MM-DD")

    now = datetime.datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    diff = target - now

    if diff.total_seconds() < 0:
        status = "⏰ Past"
        diff = now - target
    else:
        status = "⏳ Future"

    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60

    return (
        f"  {status}: {target.strftime('%Y-%m-%d (%A)')}\n"
        f"  {'─' * 40}\n"
        f"  {days} days, {hours} hours, {minutes} minutes"
    )


def _relative_time(dt: datetime.datetime) -> str:
    """Get human-readable relative time."""
    now = datetime.datetime.utcnow()
    diff = now - dt
    seconds = int(diff.total_seconds())

    if seconds < 60:
        return "just now"
    elif seconds < 3600:
        return f"{seconds // 60} minutes ago"
    elif seconds < 86400:
        return f"{seconds // 3600} hours ago"
    elif seconds < 2592000:
        return f"{seconds // 86400} days ago"
    elif seconds < 31536000:
        return f"{seconds // 2592000} months ago"
    else:
        return f"{seconds // 31536000} years ago"


def format_duration(seconds_str: str) -> str:
    """Format seconds to human-readable duration."""
    try:
        total = int(float(seconds_str.strip()))
    except ValueError:
        raise ValueError("Invalid number of seconds")

    days = total // 86400
    hours = (total % 86400) // 3600
    minutes = (total % 3600) // 60
    seconds = total % 60

    parts = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if seconds or not parts:
        parts.append(f"{seconds}s")

    return (
        f"  ⏱️ Duration: {total:,} seconds\n"
        f"  {'─' * 40}\n"
        f"  Human:  {' '.join(parts)}\n"
        f"  ISO:    P{days}DT{hours}H{minutes}M{seconds}S"
    )
