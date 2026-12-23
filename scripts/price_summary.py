"""Refresh the two dated, crawlable quotes in the Persian price-page header."""
import json
import math
import re
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from report.jalali import g2j

ROOT = Path(__file__).resolve().parents[1]
TEHRAN = ZoneInfo("Asia/Tehran")
DIGITS = str.maketrans("0123456789,", "۰۱۲۳۴۵۶۷۸۹٬")
MONTHS = "فروردین اردیبهشت خرداد تیر مرداد شهریور مهر آبان آذر دی بهمن اسفند".split()
QUOTES = {
    "usd": ("هر دلار آمریکا در بازار آزاد", "usd", "price_dollar_rl"),
    "gold18_gram": ("هر گرم طلای ۱۸ عیار", "gold", "geram18"),
}


FA_NAMES = {"AlanChand": "الان‌چند"}


def update(page, snapshot):
    received = datetime.fromisoformat(snapshot["fetched_utc"])
    if received.tzinfo is None:
        raise ValueError("Snapshot requires a timezone")
    for key, (title, chart, code) in QUOTES.items():
        record = snapshot.get("iran", {}).get(key, {})
        value = record.get("value_toman")
        if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            continue
        combined = record.get("n", 0) > 1   # the median of several sources (scripts/prices_sources.py), read at fetched_utc
        if not combined and record.get("source") != "TGJU " + code:
            continue
        try:
            stamp = datetime.fromisoformat(record["quoted_at"]) if record.get("quoted_at") else received
        except (TypeError, ValueError):
            continue
        if stamp.tzinfo is None or stamp > received + timedelta(minutes=5):
            continue
        pattern = rf"(<!--quote:{key}-->)(.*?)(<!--/quote:{key}-->)"
        slot = re.search(pattern, page, re.S)
        if not slot:
            raise ValueError(f"Missing quote slot for {key}")
        previous = re.search(r'<time datetime="([^"]+)"', slot[2])
        if previous:
            if datetime.fromisoformat(previous[1]) > stamp:
                continue
            if not combined and not record.get("quoted_at") and "زمان اعلام نرخ" in slot[2]:
                continue
        local = stamp.astimezone(TEHRAN)
        year, month, day = g2j(local.year, local.month, local.day)
        date = f"{day} {MONTHS[month - 1]} {year}، ساعت {local:%H:%M}".translate(DIGITS)
        label = "زمان اعلام نرخ" if record.get("quoted_at") else "زمان ثبت دیتومان"
        amount = f"{value:,.0f}".translate(DIGITS)
        others = "، ".join(FA_NAMES.get(s["name"], s["name"]) for s in record.get("sources") or [] if s["used"] and s["name"] != "TGJU")
        row = (f'<div><dt><a href="#{chart}">{title}</a></dt>'
               f'<dd><strong>{amount} تومان</strong><small>{label} به وقت تهران '
               f'<time datetime="{local.isoformat()}">{date}</time> · '
               f'<a href="https://www.tgju.org/profile/{code}">شبکه اطلاع‌رسانی طلا و ارز</a>{"، " + others if combined else ""}'
               '</small></dd></div>')
        page = page[:slot.start(2)] + row + page[slot.end(2):]
    return page


if __name__ == "__main__":
    path = ROOT / "prices.html"
    old = path.read_text(encoding="utf-8")
    new = update(old, json.loads((ROOT / "market/latest.json").read_text(encoding="utf-8")))
    if new != old:
        path.write_text(new, encoding="utf-8")
