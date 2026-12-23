"""Offline checks of the combining rules (scripts/prices_sources.py). Run: python3 scripts/test_prices_sources.py"""
import datetime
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
        self.assertEqual((c["value"], c["label"]), (294500, "disagree"))


if __name__ == "__main__":
    unittest.main()
