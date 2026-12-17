"""Tests for the automatic home page (scripts/home_feed.py). Run: python3 scripts/test_home_feed.py

Synthetic pools (no files are read for the lead rules) and the real site data:
  - the newest report is the lead, the next three are the picks, nothing is shown twice;
  - a lesson, a book summary, a company record or a market page is never the lead or a pick, even when newest;
  - a pin holds the lead only from its "from" until its "until", and the next article published takes it back.
"""
import datetime
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import home_feed as H  # noqa: E402

UTC = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 17, 12, 0, tzinfo=UTC)


def e(u, minutes_ago, k="story", desk="markets", ce="Markets"):
    return {"u": u, "k": k, "desk": desk, "ce": ce, "pub": NOW - datetime.timedelta(minutes=minutes_ago)}


def run(pool, pins=None):
    cfg = {"pin": pins or [], "not_lead": []}
    H.front_config = lambda: cfg
    pool = sorted(pool, key=lambda x: x["pub"], reverse=True)
    main, picks, why = H.lead(pool, NOW)
    return main["u"], [x["u"] for x in picks], why


def test():
    reports = [e(f"report-{i}.html", 60 * i) for i in range(1, 7)]
    never = [e("lesson12.html", 1, k="lesson", desk="learn", ce="Learn"),
             e("book-the-price-of-time.html", 2, desk="library", ce="Book summary"),
             e("book-new-summary.html", 3, ce="Book summary"),
             e("companies/acme.html", 4),
             e("startup-lesson-02-pricing.html", 5)]
    lead, picks, why = run(reports + never)
    assert lead == "report-1.html" and why == "newest", lead
    assert picks == ["report-2.html", "report-3.html", "report-4.html"], picks
    assert not ({lead, *picks} & {x["u"] for x in never}), (lead, picks)
    assert len({lead, *picks}) == 4

    # a new article: it leads, the others move down by one
    lead, picks, _ = run(reports + never + [e("report-new.html", 0)])
    assert lead == "report-new.html" and picks == ["report-1.html", "report-2.html", "report-3.html"], (lead, picks)

    # a pin from 10 minutes ago holds an older report in the lead until it ends ...
    pin = [{"u": "report-5.html", "from": "2026-12-17T11:50:00Z", "until": "2026-12-17T18:00:00Z"}]
    lead, picks, why = run(reports, pin)
    assert lead == "report-5.html" and why.startswith("pinned") and "report-5.html" not in picks, (lead, why)
    # ... until an article is published after the pin began
    lead, _, _ = run(reports + [e("report-after-pin.html", 5)], pin)
    assert lead == "report-after-pin.html", lead
    # a pin without "from" never holds the lead against a newer report; an ended pin is ignored
    assert run(reports, [{"u": "report-5.html", "until": "2026-12-18T00:00:00Z"}])[0] == "report-1.html"
    assert run(reports, [{"u": "report-5.html", "from": "2026-12-17T08:00:00Z", "until": "2026-12-17T11:00:00Z"}])[0] == "report-1.html"
    # a pin on a lesson or a book summary is ignored
    assert run(reports + never, [{"u": "lesson12.html", "from": "2026-12-17T11:59:00Z", "until": "2026-12-18T00:00:00Z"}])[0] == "report-1.html"
    print("synthetic: all passed")


def test_site():
    """The real data: whatever the lead and picks are now, none is a lesson, a book summary or a folder page."""
    import importlib
    importlib.reload(H)
    sys.argv = [sys.argv[0], "--live"]
    import build_front as F
    pool = H.pool(F.load(), F.published_at, F.valid_image, F.desk_of)
    main, picks, why = H.lead([x for x in pool if x["desk"] != "library"])
    for x in [main] + picks:
        assert H.can_lead(x), x["u"]
    newest = max((x for x in pool if H.can_lead(x) and x["u"] not in set(H.front_config().get("not_lead", []))), key=lambda x: x["pub"])
    assert why.startswith("pinned") or main["u"] == newest["u"], (main["u"], newest["u"])
    print(f"site: lead {main['u']} ({why}), picks {[x['u'] for x in picks]}: passed")


if __name__ == "__main__":
    test()
    if "--no-site" not in sys.argv:
        test_site()
