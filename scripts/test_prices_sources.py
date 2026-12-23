"""Offline checks of the combining rules (scripts/prices_sources.py). Run: python3 scripts/test_prices_sources.py"""
import datetime
import pathlib
import sys
import unittest

import prices_sources as P

UTC = datetime.timezone.utc
NOON = datetime.datetime(2026, 12, 22, 11, 0, tzinfo=UTC)   # 14:30 Tehran
H = datetime.timedelta(hours=1)


def prev(item, value, rows):
    sec, key = P.ITEMS[item][:2]
    return {sec: {key: {"value_toman" if sec == "iran" else "value": value, "sources": rows}}}


def row(name, value, since, read=None):
    return {"name": name, "value": value, "since": since.isoformat(), "read": (read or NOON - H / 2).isoformat(), "used": True}


class Combine(unittest.TestCase):
    def one(self, item, readings, previous=None, now=NOON):
        return P.combine({n: {item: v if isinstance(v, tuple) else (v, None)} for n, v in readings.items()}, previous or {}, now).get(item)

    def test_two_sources_give_their_mean(self):
        c = self.one("usd", {"tgju": 289500, "alanchand": 290900})
        self.assertEqual((c["value"], c["n"], c["label"]), (290200, 2, ""))

    def test_source_down_keeps_its_last_value_and_time(self):
        p = prev("usd", 290000, [row("TGJU", 289500, NOON - 2 * H), row("AlanChand", 290500, NOON - 2 * H, NOON - H)])
        c = self.one("usd", {"tgju": 289700}, p)
        self.assertEqual((c["value"], c["label"]), (289700, "single"))
        down = [s for s in c["sources"] if s["name"] == "AlanChand"][0]
        self.assertEqual((down["value"], down["read"], down["used"], down["why"]), (290500, (NOON - H).isoformat(), False, "no answer"))

    def test_all_down_gives_nothing(self):
        self.assertIsNone(self.one("usd", {}, prev("usd", 290000, [row("TGJU", 289500, NOON - H)])))

    def test_frozen_source_is_left_out_only_when_another_moves(self):
        p = prev("usd", 290000, [row("TGJU", 289500, NOON - 20 * H), row("AlanChand", 290500, NOON - H)])
        self.assertEqual(self.one("usd", {"tgju": 289500, "alanchand": 290900}, p)["names"], ["AlanChand"])
        p = prev("usd", 290000, [row("TGJU", 289500, NOON - 20 * H), row("AlanChand", 290900, NOON - 20 * H)])
        self.assertEqual(self.one("usd", {"tgju": 289500, "alanchand": 290900}, p)["n"], 2)   # a quiet market

    def test_night_hours_do_not_count_as_frozen(self):
        nine40 = datetime.datetime(2026, 12, 22, 6, 10, tzinfo=UTC)
        p = prev("usd", 290000, [row("TGJU", 289500, nine40 - 13 * H), row("AlanChand", 290500, nine40 - H / 4)])
        self.assertEqual(self.one("usd", {"tgju": 289500, "alanchand": 290900}, p, nine40)["n"], 2)

    def test_old_quote_time(self):
        c = self.one("ounce", {"yahoo": (3617.0, NOON - 2 * H), "swissquote": (3603.0, NOON), "gold-api": (3604.0, NOON)})
        self.assertNotIn("Yahoo Finance", c["names"])
        c = self.one("ounce", {"yahoo": (3617.0, NOON - 40 * H), "swissquote": (3603.0, NOON - 40 * H)})   # weekend: all equally old
        self.assertEqual(c["n"], 2)

    def test_far_and_misread(self):
        c = self.one("usdt", {"alanchand": 293318, "wallex": 293317, "tgju": 296500})
        self.assertEqual(sorted(c["names"]), ["AlanChand", "Wallex"])
        c = self.one("usd", {"tgju": 289500, "alanchand": 28950}, prev("usd", 290000, []))
        self.assertEqual((c["names"], c["label"]), (["TGJU"], "single"))
        c = self.one("usd", {"tgju": 289500, "alanchand": 299500}, prev("usd", 290000, []))
        self.assertEqual((c["value"], c["label"]), (289500, "disagree"))

    def test_one_source_far_from_the_last_price_is_not_published(self):
        p = prev("usd", 290000, [])
        self.assertIsNone(self.one("usd", {"alanchand": 28950}, p))
        self.assertIsNone(self.one("usd", {"tgju": 28950}, p))
        self.assertIsNone(self.one("btc", {"kraken": 4708.0}, prev("btc", 47088.0, [])))
        self.assertEqual(self.one("usd", {"alanchand": 340000}, p)["label"], "single")      # 17%: published
        self.assertEqual(self.one("usd", {"alanchand": 28950})["value"], 28950)             # nothing published before
        kept = {"last_known": prev("usd", 290000, [])}                                      # missing last time too
        self.assertIsNone(self.one("usd", {"alanchand": 28950}, kept))

    def test_two_far_apart_give_the_main_source(self):
        c = self.one("usd", {"alanchand": 299500, "tgju": 289500}, prev("usd", 290000, []))
        self.assertEqual((c["value"], c["n"], c["names"], c["label"]), (289500, 1, ["TGJU"], "disagree"))
        self.assertEqual([(s["name"], s["used"]) for s in c["sources"]], [("AlanChand", False), ("TGJU", True)])
        self.assertGreater(c["spread"], 1.7)
        c = self.one("brent", {"yahoo": 90.0, "tgju": 95.0}, prev("brent", 91.0, []))
        self.assertEqual((c["value"], c["names"], c["label"]), (90.0, ["Yahoo Finance"], "disagree"))
        self.assertIsNone(self.one("btc", {"kraken": 47000.0, "coinbase": 49000.0}, prev("btc", 47088.0, [])))   # no main source
        self.assertIsNone(self.one("usd", {"tgju": 28950, "alanchand": 150000}, prev("usd", 290000, [])))        # main one misread

    def apply(self, readings, value):
        """apply() on a whole snapshot, with the readers replaced: what ends up in the usd entry of latest.json."""
        result = {"iran": {"usd": {"value_toman": value, "source": "TGJU price_dollar_rl", "chg": 0.1}} if value else {}, "global": {}, "errors": {}}
        real, P.read_all = P.read_all, lambda r, t: ({n: {"usd": (v, None)} for n, v in readings.items()}, {})
        try:
            P.apply(result, {}, prev("usd", 290000, []), NOON)
        finally:
            P.read_all = real
        return result

    def test_apply(self):
        for readings, value in (({"alanchand": 28950}, None), ({"tgju": 28950}, 28950)):   # the raw reading does not slip through
            r = self.apply(readings, value)
            self.assertNotIn("usd", r["iran"])
            self.assertIn("withheld_usd", r["errors"])
        e = self.apply({"tgju": 289500, "alanchand": 299500}, 289500)["iran"]["usd"]
        self.assertEqual((e["value_toman"], e["label"], e["source"], e["chg"]), (289500, "disagree", "TGJU price_dollar_rl", 0.1))

    def test_card_source_line(self):
        """The source lines of the card name only the sources a price on it came from."""
        import importlib.util
        path = pathlib.Path(__file__).resolve().parent / "report" / "build.py"
        sys.path.insert(0, str(path.parent))
        spec = importlib.util.spec_from_file_location("card_build", path); card = importlib.util.module_from_spec(spec); spec.loader.exec_module(card)
        src = lambda *a: {"sources": [{"name": n, "used": u} for n, u in a]}
        L = {"iran": {"usd": src(("TGJU", True), ("AlanChand", True))}, "global": {"btc": src(("Kraken", True), ("AlanChand", True)), "natgas": {"source": "Yahoo Finance NG=F"}}, "forex": {}}
        self.assertEqual(card.fa_sources(L), "شبکهٔ اطلاع‌رسانی طلا و ارز، الان‌چند و یاهو فاینانس")
        self.assertEqual(card.en_world_sources(L), "Yahoo Finance, AlanChand, Kraken")
        L["global"]["gold"] = src(("Swissquote", True), ("GoldAPI", False)); L["global"]["zinc"] = {"source": "TGJU basemetal-zinc"}
        self.assertEqual(card.en_world_sources(L), "Yahoo Finance, AlanChand, Kraken, Swissquote")   # not used: not named
        del L["global"]["gold"], L["global"]["zinc"]
        L["iran"]["usd"] = src(("TGJU", True), ("AlanChand", False)); L["global"]["btc"] = src(("Kraken", True))
        self.assertEqual(card.fa_sources(L), "شبکهٔ اطلاع‌رسانی طلا و ارز و یاهو فاینانس")
        self.assertEqual(card.en_world_sources(L), "Yahoo Finance, Kraken")
        L["iran"]["usd"] = src(("TGJU", False), ("AlanChand", True))
        self.assertEqual(card.fa_sources(L), "الان‌چند و یاهو فاینانس")
        L["iran"]["usd"] = {"source": "TGJU price_dollar_rl"}   # a file from before the combined prices
        self.assertEqual(card.fa_sources(L), "شبکهٔ اطلاع‌رسانی طلا و ارز و یاهو فاینانس")


if __name__ == "__main__":
    unittest.main()
