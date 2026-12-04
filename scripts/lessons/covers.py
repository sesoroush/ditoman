#!/usr/bin/env python3
"""Bilingual cover images for the lessons built by scripts/lessons/build.py.

Cream editorial card in the Ditoman style (same family as the lesson 11 cover): logo and
wordmark, lesson badge, English and Persian titles at the same weight, a flat vector
illustration drawn here (not a photo), and the black footer bar.
Output: lessonNN-cover.jpg, 1254 x 1254. The English-only cover is made by scripts/en_covers.py.

Run from the repo root: python3 scripts/lessons/covers.py [lesson12 ...]
"""
import html
import importlib.util
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = Path(__file__).resolve().parent / "data"
FONTS = ROOT / "scripts" / "report" / "fonts"
YEKAN = ROOT / "fonts" / "iranyekanx"
LOGO = ROOT / "tmn-logo-512.png"
SIZE = 1254

INK, TEAL, MINT, YELLOW, SAFFRON, CREAM, WHITE = "#101F22", "#0F7C74", "#57D9C7", "#FFAD00", "#F2A01F", "#F4EFE4", "#FFFDF8"


# ---- drawing helpers (all coordinates in a 480 x 480 box) ----
def coin(x, y, r, sym="$", fill=YELLOW, ink=INK):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .72:.0f}" fill="none" stroke="{ink}" stroke-width="3" opacity=".45"/>'
            f'<text x="{x}" y="{y + r * .36:.0f}" font-family="Bricolage" font-weight="800" font-size="{r:.0f}" text-anchor="middle" fill="{ink}">{sym}</text>')


def note(x, y, w, h, fill=MINT, rot=0):
    cx, cy = x + w / 2, y + h / 2
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{h * .26:.0f}" fill="none" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x + 14}" y="{y + 12}" width="22" height="10" rx="3" fill="{INK}" opacity=".5"/>'
            f'<rect x="{x + w - 36}" y="{y + h - 22}" width="22" height="10" rx="3" fill="{INK}" opacity=".5"/></g>')


def card(x, y, w, h, fill=INK, rot=0):
    cx, cy = x + w / 2, y + h / 2
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x + 22}" y="{y + 30}" width="{w * .2:.0f}" height="{h * .22:.0f}" rx="6" fill="{YELLOW}"/>'
            f'<rect x="{x + 22}" y="{y + h - 46}" width="{w * .55:.0f}" height="10" rx="5" fill="{MINT}"/>'
            f'<rect x="{x + 22}" y="{y + h - 26}" width="{w * .32:.0f}" height="8" rx="4" fill="{MINT}" opacity=".6"/></g>')


def phone(x, y, w, h, inner=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{INK}"/>'
            f'<rect x="{x + 10}" y="{y + 12}" width="{w - 20}" height="{h - 24}" rx="18" fill="{WHITE}"/>'
            f'<rect x="{x + w / 2 - 22}" y="{y + 18}" width="44" height="8" rx="4" fill="{INK}"/>' + inner)


def bank(x, y, s=1.0, fill=WHITE):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 70 L100 10 L200 70 Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            + "".join(f'<rect x="{24 + i * 44}" y="82" width="22" height="78" fill="{MINT}" stroke="{INK}" stroke-width="5"/>' for i in range(4))
            + f'<rect x="0" y="164" width="200" height="22" rx="4" fill="{fill}" stroke="{INK}" stroke-width="6"/><circle cx="100" cy="48" r="10" fill="{YELLOW}" stroke="{INK}" stroke-width="4"/></g>')


def globe(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{MINT}" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r * .45:.0f}" ry="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x - r} {y} H{x + r} M{x - r * .86:.0f} {y - r * .5:.0f} H{x + r * .86:.0f} M{x - r * .86:.0f} {y + r * .5:.0f} H{x + r * .86:.0f}" stroke="{INK}" stroke-width="4" fill="none"/>')


def lock(x, y, s=1.0, fill=YELLOW):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M26 60 V40 a34 34 0 0 1 68 0 V60" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<rect x="0" y="58" width="120" height="96" rx="18" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="60" cy="98" r="12" fill="{INK}"/><rect x="54" y="100" width="12" height="30" rx="5" fill="{INK}"/></g>')


def shield(x, y, s=1.0, fill=MINT, mark="check"):
    m = ('<path d="M34 78 L58 102 L98 54" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' % INK
         if mark == "check" else
         '<path d="M66 44 V92" stroke="%s" stroke-width="14" stroke-linecap="round"/><circle cx="66" cy="118" r="9" fill="%s"/>' % (INK, INK))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M66 0 L132 24 V80 C132 124 104 152 66 168 C28 152 0 124 0 80 V24 Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>{m}</g>')


def key(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="40" cy="40" r="34" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/><circle cx="40" cy="40" r="12" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M72 40 H190 V66 M150 40 V60" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>')


def arrow(d, color=INK, w=10):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#ah-{color[1:]})"/>'


def chart(points, color=TEAL, w=10):
    return f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def goldbar(x, y, w=170):
    h = w * .42
    return (f'<path d="M{x + w * .16:.0f} {y} H{x + w * .84:.0f} L{x + w} {y + h:.0f} H{x} Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x + w * .3:.0f} {y + h * .3:.0f} H{x + w * .7:.0f}" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".5"/>')


def basket(x, y, s=1.0, fill=WHITE):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M20 50 L60 0 M140 50 L100 0" stroke="{INK}" stroke-width="8" stroke-linecap="round" fill="none"/>'
            f'<path d="M0 50 H160 L140 140 H20 Z" fill="{fill}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M50 74 V118 M80 74 V118 M110 74 V118" stroke="{TEAL}" stroke-width="7" stroke-linecap="round"/></g>')


def bot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M90 0 V26" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><circle cx="90" cy="0" r="10" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="0" y="26" width="180" height="130" rx="34" fill="{MINT}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="58" cy="84" r="16" fill="{INK}"/><circle cx="122" cy="84" r="16" fill="{INK}"/><circle cx="63" cy="79" r="5" fill="{WHITE}"/><circle cx="127" cy="79" r="5" fill="{WHITE}"/>'
            f'<path d="M62 122 Q90 138 118 122" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="-18" y="70" width="18" height="44" rx="8" fill="{INK}"/><rect x="180" y="70" width="18" height="44" rx="8" fill="{INK}"/></g>')


def calendar(x, y, s=1.0):
    cells = "".join(f'<rect x="{18 + c * 36}" y="{62 + r * 30}" width="24" height="18" rx="4" fill="{(YELLOW if (r, c) in ((0, 1), (1, 1), (2, 1), (0, 3)) else INK)}" opacity="{1 if (r, c) in ((0, 1), (1, 1), (2, 1), (0, 3)) else .18}"/>'
                    for r in range(3) for c in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="14" width="180" height="150" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0 46 H180" stroke="{INK}" stroke-width="6"/><rect x="0" y="14" width="180" height="32" rx="14" fill="{TEAL}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M44 0 V28 M136 0 V28" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>{cells}</g>')


def chain(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<rect x="{i * 96}" y="0" width="74" height="74" rx="16" fill="{(MINT, WHITE, MINT)[i]}" stroke="{INK}" stroke-width="6"/>' for i in range(3))
        + f'<path d="M74 37 H96 M170 37 H192" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>')


def tag(x, y, text, fill=INK, color=WHITE, size=26):
    w = 26 + len(text) * size * .58
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size + 22}" rx="{(size + 22) / 2:.0f}" fill="{fill}"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + size + 4}" font-family="Bricolage" font-weight="800" font-size="{size}" text-anchor="middle" fill="{color}">{text}</text>')


ART = {
    # inflation: the same note, a shrinking basket, a rising price line
    "lesson12": lambda: basket(20, 70, 1.25) + basket(210, 150, .85) + basket(350, 215, .5)
    + note(40, 320, 190, 100, MINT, -6) + chart("250,420 310,380 360,395 440,300", SAFFRON, 12)
    + arrow("M410 330 L446 292", SAFFRON, 12),
    # custody: bank, phone wallet, key
    "lesson13": lambda: bank(20, 60, 1.0) + phone(270, 110, 170, 300,
        coin(355, 215, 44, "₿") + f'<rect x="298" y="290" width="114" height="16" rx="8" fill="{MINT}"/><rect x="298" y="320" width="80" height="12" rx="6" fill="{INK}" opacity=".25"/>')
    + key(40, 330, 1.0, 0),
    # card payment: card, reader, messages
    "lesson14": lambda: phone(250, 60, 190, 330,
        f'<rect x="280" y="110" width="130" height="70" rx="12" fill="{MINT}"/><text x="345" y="158" font-family="Bricolage" font-weight="800" font-size="40" text-anchor="middle" fill="{INK}">OK</text>'
        + "".join(f'<circle cx="{300 + c * 45}" cy="{225 + r * 45}" r="14" fill="{INK}" opacity=".2"/>' for r in range(3) for c in range(3)))
    + card(20, 190, 250, 160, INK, -12)
    + f'<path d="M150 120 q30 -40 70 -30 M165 150 q22 -26 50 -20" fill="none" stroke="{SAFFRON}" stroke-width="10" stroke-linecap="round"/>',
    # cross-border: globe, two notes, dashed route
    "lesson15": lambda: globe(240, 220, 150)
    + f'<path d="M70 330 Q240 40 410 330" fill="none" stroke="{SAFFRON}" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round"/>'
    + note(0, 320, 150, 84, WHITE, -8) + note(330, 320, 150, 84, YELLOW, 8) + coin(240, 90, 44, "$"),
    # transaction: wallet to wallet across blocks
    "lesson16": lambda: chain(100, 60, 1.0) + phone(20, 190, 140, 250, coin(90, 300, 36, "₿") + f'<rect x="48" y="360" width="84" height="14" rx="7" fill="{INK}" opacity=".25"/>')
    + phone(320, 190, 140, 250, f'<path d="M352 310 L378 336 L430 280" fill="none" stroke="{TEAL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')
    + arrow("M176 310 H296", SAFFRON, 12) + tag(178, 236, "0x…", INK, MINT, 24),
    # scams: shield, hook, warning
    "lesson17": lambda: shield(150, 60, 1.6, MINT, "check")
    + f'<path d="M70 40 V250 q0 60 46 60 q40 0 40 -44" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M146 280 l10 -24 l12 26" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    + f'<path d="M390 290 L460 410 H320 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M390 330 V370" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="390" cy="390" r="8" fill="{INK}"/>'
    + key(30, 360, .8, 0),
    # gold, dollar, bitcoin
    "lesson18": lambda: goldbar(20, 300, 210) + goldbar(60, 232, 150) + note(230, 110, 220, 120, MINT, 8)
    + coin(350, 320, 86, "₿") + chart("30,170 90,120 140,150 200,70", TEAL, 10) + coin(120, 90, 0.01, ""),
    # pay later: calendar of instalments, card, growing coins
    "lesson19": lambda: calendar(30, 60, 1.35) + card(220, 250, 240, 150, INK, 8)
    + coin(70, 380, 34, "1") + coin(150, 372, 42, "2") + f'<path d="M300 110 q60 -50 120 10" fill="none" stroke="{SAFFRON}" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 20"/>',
    # banks: building fading into a phone
    "lesson20": lambda: f'<g opacity=".55">{bank(10, 120, 1.15)}</g>' + phone(260, 70, 190, 340, bank(300, 150, .55, MINT)
        + f'<rect x="296" y="290" width="118" height="16" rx="8" fill="{YELLOW}"/><rect x="296" y="322" width="86" height="12" rx="6" fill="{INK}" opacity=".25"/><rect x="296" y="348" width="104" height="12" rx="6" fill="{INK}" opacity=".25"/>')
    + arrow("M150 80 Q230 30 290 70", SAFFRON, 10),
    # AI: assistant, coin, sparkle
    "lesson21": lambda: bot(60, 90, 1.5) + coin(380, 330, 70, "$")
    + f'<path d="M400 60 l12 34 l34 12 l-34 12 l-12 34 l-12 -34 l-34 -12 l34 -12 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    + f'<rect x="70" y="360" width="220" height="70" rx="22" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><rect x="96" y="384" width="120" height="12" rx="6" fill="{TEAL}"/><rect x="96" y="404" width="80" height="10" rx="5" fill="{INK}" opacity=".25"/>',
    # budget: three piles of coins, a note, a pie of 50/30/20
    "lesson22": lambda: f'<circle cx="170" cy="200" r="120" fill="{TEAL}" stroke="{INK}" stroke-width="6"/><path d="M170 200 L170 80 A120 120 0 0 1 274 260 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M170 200 L274 260 A120 120 0 0 1 220 312 Z" fill="{MINT}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    + note(250, 60, 200, 100, WHITE, 8) + coin(380, 330, 60, "$") + coin(300, 400, 40, "$") + tag(60, 400, "50/30/20", INK, MINT, 34),
    # emergency fund: shield over a jar of coins
    "lesson23": lambda: shield(60, 40, 1.5, MINT, "check")
    + f'<rect x="270" y="190" width="170" height="220" rx="30" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><rect x="290" y="165" width="130" height="34" rx="12" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>'
    + coin(355, 330, 46, "$") + coin(330, 260, 30, "$") + calendar(40, 330, .7),
    # interest: two growth curves, simple vs compound
    "lesson24": lambda: f'<path d="M40 420 H450 M40 420 V60" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    + chart("40,400 150,350 260,300 440,215", TEAL, 12) + chart("40,400 150,370 260,290 360,180 440,60", SAFFRON, 14)
    + coin(110, 110, 50, "%") + coin(400, 90, 34, "$"),
    # exchange rate: two notes, swap arrows
    "lesson25": lambda: note(20, 70, 210, 110, YELLOW, -8) + note(250, 290, 210, 110, MINT, 8)
    + arrow("M120 230 Q240 200 330 270", SAFFRON, 12) + arrow("M360 230 Q250 270 150 340", INK, 12)
    + coin(380, 110, 56, "$") + coin(100, 380, 46, "€"),
    # central bank: columned building with a dial
    "lesson26": lambda: bank(60, 90, 1.7, WHITE) + coin(390, 120, 52, "%") + coin(400, 360, 44, "$")
    + f'<circle cx="100" cy="400" r="40" fill="{MINT}" stroke="{INK}" stroke-width="6"/><path d="M100 400 L124 376" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
    # who runs a chain: a block chain with a pickaxe-like key and a lock
    "lesson27": lambda: chain(30, 120, 1.2) + lock(60, 290, 1.1, YELLOW) + coin(380, 340, 64, "₿") + key(200, 410, .6, 0)
    + tag(40, 60, "PoW · PoS", INK, MINT, 34),
    # smart contract: vending machine
    "lesson28": lambda: f'<rect x="120" y="40" width="240" height="380" rx="22" fill="{WHITE}" stroke="{INK}" stroke-width="7"/><rect x="146" y="70" width="140" height="230" rx="12" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'
    + "".join(f'<rect x="{160 + c * 40}" y="{90 + r * 66}" width="28" height="44" rx="6" fill="{YELLOW}" stroke="{INK}" stroke-width="3"/>' for r in range(3) for c in range(3))
    + f'<rect x="302" y="90" width="40" height="86" rx="8" fill="{INK}"/><circle cx="322" cy="210" r="14" fill="{SAFFRON}" stroke="{INK}" stroke-width="4"/><rect x="156" y="334" width="120" height="60" rx="10" fill="{INK}"/>'
    + coin(60, 120, 36, "Ξ") + tag(20, 420, "if … then", INK, MINT, 30),
    # coin vs token: a big coin and small tokens riding on it
    "lesson29": lambda: coin(210, 260, 140, "₿") + coin(60, 80, 44, "T") + coin(160, 70, 36, "U") + coin(380, 90, 52, "T", MINT)
    + coin(420, 330, 40, "U", WHITE) + tag(30, 420, "coin · token", INK, MINT, 30),
    # halving: a coin cut in half with falling steps
    "lesson30": lambda: '<defs><clipPath id="hl"><rect x="0" y="0" width="150" height="480"/></clipPath><clipPath id="hr"><rect x="150" y="0" width="330" height="480"/></clipPath></defs>'
    + '<g clip-path="url(#hl)" transform="translate(-22 0)">' + coin(150, 170, 110, "₿") + '</g><g clip-path="url(#hr)" transform="translate(22 0)">' + coin(150, 170, 110, "₿") + '</g>'
    + f'<path d="M270 270 H470 M270 270 V440" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    + "".join(f'<rect x="{292 + i * 44}" y="{300 + i * 26}" width="34" height="{140 - i * 26}" rx="6" fill="{[YELLOW, SAFFRON, MINT, TEAL][i]}" stroke="{INK}" stroke-width="4"/>' for i in range(4))
    + tag(30, 400, "÷ 2", INK, YELLOW, 40),
    # wallets: phone (software), device (hardware), three keys (multi-signature)
    "lesson31": lambda: phone(30, 70, 150, 270, coin(65, 150, 36, "₿")) + f'<rect x="220" y="150" width="130" height="190" rx="22" fill="{INK}"/><rect x="242" y="176" width="86" height="56" rx="8" fill="{MINT}"/><circle cx="285" cy="290" r="18" fill="{YELLOW}" stroke="{WHITE}" stroke-width="4"/>'
    + key(290, 60, .8, 20) + key(300, 190, .8, 0) + key(290, 310, .8, -20) + tag(30, 420, "2 of 3", INK, YELLOW, 32),
    # centralised vs decentralised exchange: a bank-like building and a pool of two coins
    "lesson32": lambda: bank(20, 90, 1.1, WHITE) + f'<ellipse cx="350" cy="300" rx="120" ry="60" fill="{MINT}" stroke="{INK}" stroke-width="6"/>'
    + coin(300, 270, 46, "Ξ") + coin(400, 270, 46, "$", WHITE) + arrow("M200 200 C 250 160, 300 160, 330 210", TEAL) + tag(240, 420, "x · y = k", INK, MINT, 30),
    # impermanent loss: a balance scale tilting
    "lesson33": lambda: f'<path d="M240 70 V400 M150 400 H330" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M80 150 L400 110" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    + f'<path d="M50 150 h100 l-20 60 h-60 z" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><path d="M350 110 h100 l-20 60 h-60 z" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>'
    + coin(100, 130, 30, "Ξ") + coin(400, 90, 30, "$", MINT) + chart("60,360 150,330 230,350 320,280 420,300", SAFFRON) + tag(30, 420, "−5.7%", INK, YELLOW, 32),
    # approvals: a key on a hook with a revoke cross
    "lesson34": lambda: shield(40, 60, 1.4, MINT, "check") + key(200, 160, 1.1, -20) + f'<circle cx="370" cy="320" r="70" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><path d="M335 285 L405 355 M405 285 L335 355" stroke="#D84A3A" stroke-width="12" stroke-linecap="round"/>'
    + tag(30, 420, "approve → 0", INK, MINT, 30),
    # whitepaper: a paper with a magnifier and a clock
    "lesson35": lambda: f'<rect x="60" y="50" width="250" height="330" rx="14" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
    + "".join(f'<rect x="90" y="{90 + i * 40}" width="{190 - (i % 3) * 40}" height="14" rx="7" fill="{[TEAL, MINT, INK][i % 3]}"/>' for i in range(7))
    + f'<circle cx="320" cy="300" r="70" fill="none" stroke="{INK}" stroke-width="12"/><path d="M370 350 L440 420" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
    + f'<circle cx="400" cy="110" r="52" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/><path d="M400 80 V112 L420 124" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>' + tag(30, 420, "15 min", INK, YELLOW, 32),
    # tokenomics: a pie of supply with a lock and a calendar
    "lesson36": lambda: f'<circle cx="190" cy="200" r="140" fill="{MINT}" stroke="{INK}" stroke-width="6"/><path d="M190 200 L190 60 A140 140 0 0 1 320 250 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/><path d="M190 200 L320 250 A140 140 0 0 1 120 320 Z" fill="{TEAL}" stroke="{INK}" stroke-width="6"/>'
    + lock(340, 230, .9, SAFFRON) + calendar(330, 40, .8) + tag(30, 420, "supply", INK, MINT, 32),
    # market cap and volume: bars and a price line
    "lesson37": lambda: f'<path d="M40 400 H450 M40 400 V60" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    + "".join(f'<rect x="{70 + i * 64}" y="{400 - h}" width="40" height="{h}" rx="6" fill="{[MINT, TEAL, YELLOW, MINT, SAFFRON, TEAL][i]}" stroke="{INK}" stroke-width="4"/>' for i, h in enumerate([120, 190, 90, 240, 160, 280]))
    + chart("70,240 140,190 200,230 270,140 330,170 420,90", INK, 8) + tag(30, 420, "price × supply", INK, YELLOW, 28),
    # buying in steps: a staircase of coins
    "lesson38": lambda: "".join(coin(80 + i * 95, 330 - i * 70, 40, "$", [YELLOW, MINT, WHITE, YELLOW][i]) for i in range(4))
    + f'<path d="M40 380 H140 V310 H235 V240 H330 V170 H440" fill="none" stroke="{TEAL}" stroke-width="10" stroke-linejoin="round"/>' + calendar(300, 290, .8) + tag(30, 420, "100 / month", INK, MINT, 30),
    # fear and greed: a gauge with a needle
    "lesson39": lambda: f'<path d="M60 330 A180 180 0 0 1 420 330" fill="none" stroke="#D84A3A" stroke-width="40"/><path d="M240 150 A180 180 0 0 1 420 330" fill="none" stroke="{MINT}" stroke-width="40"/><path d="M150 176 A180 180 0 0 1 240 150" fill="none" stroke="{YELLOW}" stroke-width="40"/>'
    + f'<path d="M240 330 L330 200" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="240" cy="330" r="22" fill="{INK}"/>' + tag(30, 420, "fear · greed", INK, YELLOW, 30),
    # stocks, bonds, funds: a certificate, a share chart and a basket
    "lesson40": lambda: f'<rect x="40" y="60" width="190" height="130" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><path d="M70 100 H200 M70 130 H170 M70 160 H140" stroke="{TEAL}" stroke-width="8" stroke-linecap="round"/>'
    + chart("260,190 300,150 340,170 380,100 430,120", SAFFRON) + basket(120, 230, 1.1, WHITE) + coin(380, 320, 50, "%") + tag(30, 420, "share · bond · fund", INK, MINT, 26),
    # record-keeping: a ledger with a pen
    "lesson41": lambda: f'<rect x="60" y="50" width="300" height="340" rx="14" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
    + "".join(f'<path d="M80 {100 + i * 42} H340" stroke="{[TEAL, MINT][i % 2]}" stroke-width="6"/>' for i in range(7))
    + f'<path d="M110 70 V380" stroke="{SAFFRON}" stroke-width="5"/><path d="M360 120 L440 40 L460 60 L380 140 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>' + tag(30, 420, "date · amount · hash", INK, YELLOW, 26),
    # DeFi: a vault with collateral and a loan coin
    "lesson42": lambda: f'<rect x="60" y="80" width="230" height="230" rx="20" fill="{INK}"/><circle cx="175" cy="195" r="62" fill="{MINT}" stroke="{WHITE}" stroke-width="6"/><path d="M175 150 V240 M130 195 H220" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    + coin(360, 130, 54, "Ξ") + coin(370, 290, 50, "$", MINT) + arrow("M310 200 C 340 200, 350 230, 355 245", TEAL) + tag(30, 420, "collateral → loan", INK, MINT, 28),
    # tokenisation: a building split into tiles
    "lesson43": lambda: f'<rect x="60" y="70" width="220" height="310" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
    + "".join(f'<rect x="{80 + c * 66}" y="{95 + r * 70}" width="46" height="50" fill="{[MINT, YELLOW, TEAL][(r + c) % 3]}" stroke="{INK}" stroke-width="3"/>' for r in range(4) for c in range(3))
    + "".join(coin(340 + (i % 2) * 70, 110 + i * 70, 30, "T", [YELLOW, MINT][i % 2]) for i in range(4)) + tag(30, 420, "1,000,000 tokens", INK, YELLOW, 28),
    # NFTs: a framed picture with a unique number
    "lesson44": lambda: f'<rect x="70" y="60" width="280" height="280" rx="10" fill="{YELLOW}" stroke="{INK}" stroke-width="8"/><rect x="100" y="90" width="220" height="220" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'
    + f'<circle cx="210" cy="180" r="50" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><path d="M120 300 L180 230 L230 280 L270 240 L310 300 Z" fill="{TEAL}"/>' + tag(250, 360, "#0721", INK, MINT, 32) + tag(30, 420, "one of a kind", INK, YELLOW, 28),
    # identity: a card with a check and a hidden part
    "lesson45": lambda: f'<rect x="40" y="90" width="320" height="210" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><circle cx="110" cy="170" r="40" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'
    + f'<rect x="170" y="140" width="160" height="18" rx="9" fill="{INK}"/><rect x="170" y="180" width="160" height="18" rx="9" fill="{INK}"/><rect x="170" y="220" width="110" height="18" rx="9" fill="{TEAL}"/>'
    + shield(330, 220, 1.0, YELLOW, "check") + tag(30, 420, "18+ : yes", INK, MINT, 32),
    # DAO: a ballot box with tokens
    "lesson46": lambda: f'<rect x="90" y="180" width="260" height="200" rx="14" fill="{TEAL}" stroke="{INK}" stroke-width="6"/><rect x="170" y="176" width="100" height="14" rx="7" fill="{INK}"/>'
    + f'<rect x="170" y="70" width="100" height="120" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><path d="M195 130 L215 150 L250 105" fill="none" stroke="{TEAL}" stroke-width="10" stroke-linecap="round"/>'
    + coin(60, 110, 34, "T") + coin(400, 120, 34, "T", MINT) + coin(410, 320, 30, "T", WHITE) + tag(30, 420, "vote · quorum", INK, YELLOW, 30),
    # energy: a lightning bolt over a chip
    "lesson47": lambda: f'<rect x="120" y="150" width="240" height="240" rx="22" fill="{INK}"/>'
    + "".join(f'<path d="M{150 + i * 45} 140 V120 M{150 + i * 45} 400 V420" stroke="{INK}" stroke-width="8"/>' for i in range(5))
    + f'<path d="M260 40 L170 250 H240 L210 400 L330 180 H260 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' + tag(30, 420, "−99.99%", INK, MINT, 32),
    # machines paying: a car and a charger with small coins
    "lesson48": lambda: f'<rect x="40" y="220" width="220" height="90" rx="30" fill="{MINT}" stroke="{INK}" stroke-width="6"/><circle cx="90" cy="320" r="28" fill="{INK}"/><circle cx="210" cy="320" r="28" fill="{INK}"/>'
    + f'<rect x="340" y="120" width="90" height="220" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="6"/><rect x="358" y="145" width="54" height="40" rx="6" fill="{TEAL}"/><path d="M340 280 C 300 280, 290 250, 262 250" fill="none" stroke="{INK}" stroke-width="8"/>'
    + "".join(coin(120 + i * 48, 140 - (i % 2) * 30, 18, "s", [YELLOW, WHITE][i % 2]) for i in range(4)) + tag(30, 420, "per minute", INK, YELLOW, 30),
    # hidden costs: a price tag with three slices
    "lesson49": lambda: f'<path d="M60 120 H300 L400 230 L300 340 H60 Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="340" cy="230" r="16" fill="{INK}"/>'
    + f'<rect x="90" y="160" width="60" height="140" fill="{YELLOW}" stroke="{INK}" stroke-width="4"/><rect x="160" y="200" width="60" height="100" fill="{MINT}" stroke="{INK}" stroke-width="4"/><rect x="230" y="240" width="60" height="60" fill="#D84A3A" stroke="{INK}" stroke-width="4"/>'
    + tag(30, 420, "fee · spread · slippage", INK, MINT, 24),
    # ten-year plan: a road with milestones up a hill
    "lesson50": lambda: f'<path d="M40 400 C 160 380, 160 260, 260 250 S 380 120, 450 70" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M40 400 C 160 380, 160 260, 260 250 S 380 120, 450 70" fill="none" stroke="{YELLOW}" stroke-width="6" stroke-dasharray="18 16"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="{c}" stroke="{INK}" stroke-width="5"/>' for x, y, c in [(110, 382, MINT), (210, 290, TEAL), (320, 210, MINT), (420, 95, SAFFRON)])
    + tag(30, 420, "10 years", INK, MINT, 32),
}

CSS = """
@font-face { font-family: Bricolage; src: url('%(fonts)s/BricolageGrotesque.ttf'); font-weight: 200 800; }
@font-face { font-family: PlayfairI; src: url('%(fonts)s/PlayfairDisplay-Italic.ttf'); font-style: italic; }
@font-face { font-family: Yekan; src: url('%(yekan)s/IRANYekanXFaNum-Black.woff2'); font-weight: 900; }
@font-face { font-family: Yekan; src: url('%(yekan)s/IRANYekanXFaNum-Medium.woff2'); font-weight: 500; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1254px; height: 1254px; }
body { background: #F4EFE4; color: #101F22; font-family: Bricolage, sans-serif; position: relative; overflow: hidden; }
.top { position: absolute; left: 84px; right: 84px; top: 70px; display: flex; justify-content: space-between; align-items: center; }
.brand { display: flex; align-items: center; gap: 20px; font-weight: 300; font-size: 36px; letter-spacing: .34em; }
.brand img { width: 76px; height: 76px; }
.badge { border: 3px solid #0F7C74; color: #0F7C74; border-radius: 999px; padding: 12px 26px; font-weight: 800; font-size: 24px; letter-spacing: .14em; }
.rule { position: absolute; left: 84px; top: 222px; width: 124px; height: 9px; border-radius: 5px; background: #0F7C74; }
.art { position: absolute; right: 60px; top: 190px; width: 470px; height: 470px; }
.disc { position: absolute; right: 30px; top: 170px; width: 520px; height: 520px; border-radius: 50%%; background: radial-gradient(circle at 35%% 30%%, rgba(87,217,199,.42), rgba(87,217,199,.14) 70%%); }
.titles { position: absolute; left: 84px; top: 262px; width: 600px; }
.fat { position: absolute; left: 84px; right: 84px; top: 690px; }
h1 { font-weight: 800; letter-spacing: -.02em; line-height: 1.08; }
h1.fa { font-family: Yekan, sans-serif; font-weight: 900; letter-spacing: 0; direction: rtl; text-align: right; line-height: 1.32; }
.sub { position: absolute; left: 84px; right: 84px; bottom: 150px; display: grid; gap: 10px; }
.sub p { font-size: 30px; line-height: 1.4; color: #37484B; }
.sub p.fa { font-family: Yekan, sans-serif; font-weight: 500; direction: rtl; text-align: right; font-size: 29px; line-height: 1.7; }
.foot { position: absolute; left: 0; right: 0; bottom: 0; height: 124px; background: #0B1416; color: #F2F0E9; display: flex; justify-content: space-between; align-items: center; padding: 0 84px; }
.foot span { font-weight: 700; font-size: 25px; letter-spacing: .2em; }
.foot i { font-family: PlayfairI, serif; font-style: italic; font-size: 36px; color: #57D9C7; }
"""

# short cover lines (English, Persian); the full subtitle is on the page
LINES = {
    "lesson12": ("Inflation, real returns and the rule of 72, in plain words.", "تورم، بازده واقعی و قاعده‌ی ۷۲ به زبان ساده."),
    "lesson13": ("Bank, exchange or personal wallet: who holds the key?", "بانک، صرافی یا کیف پول شخصی: کلید دست کیست؟"),
    "lesson14": ("One purchase, five players, and money that arrives later.", "یک خرید، پنج بازیگر و پولی که دیرتر می‌رسد."),
    "lesson15": ("SWIFT, correspondent banks, hidden costs and stablecoins.", "سوئیفت، بانک کارگزار، هزینه‌ی پنهان و استیبل‌کوین."),
    "lesson16": ("Three checks before you press Send.", "سه بررسی پیش از زدن دکمه‌ی ارسال."),
    "lesson17": ("Five common traps and one habit for each.", "پنج تله‌ی رایج و یک عادت برای هر کدام."),
    "lesson18": ("Four plain questions, three very different assets.", "چهار پرسش ساده، سه دارایی کاملاً متفاوت."),
    "lesson19": ("What an instalment plan really costs.", "خرید قسطی واقعاً چقدر تمام می‌شود."),
    "lesson20": ("Neobanks, fintech and open banking, explained.", "نئوبانک، فین‌تک و بانکداری باز به زبان ساده."),
    "lesson21": ("What works today, what is coming, and the new risks.", "چه چیزی امروز کار می‌کند، چه در راه است و ریسک‌های تازه."),
    "lesson22": ("Where the month goes, and a simple 50/30/20 split.", "پول ماه کجا می‌رود و یک تقسیم ساده‌ی ۵۰/۳۰/۲۰."),
    "lesson23": ("How big a safety net, where to keep it, how to start.", "صندوق روز مبادا چقدر، کجا و از کجا شروع شود."),
    "lesson24": ("Simple, compound and daily interest with numbers you can check.", "سود ساده، مرکب و روزشمار با عددهایی که می‌شود وارسی کرد."),
    "lesson25": ("The same shirt, two rates: floating and pegged.", "یک پیراهن، دو نرخ: شناور و مهارشده."),
    "lesson26": ("From Sweden in 1668 to the jobs central banks do today.", "از سوئد ۱۶۶۸ تا کارهای امروز بانک‌های مرکزی."),
    "lesson27": ("Miners, validators and nodes: how strangers agree.", "استخراج‌کننده، اعتبارسنج و نود: غریبه‌ها چطور توافق می‌کنند."),
    "lesson28": ("A program that runs by itself, like a vending machine.", "برنامه‌ای که خودش اجرا می‌شود، مثل دستگاه فروش."),
    "lesson29": ("One question tells a coin from a token.", "یک پرسش کوین را از توکن جدا می‌کند."),
    "lesson30": ("50, 25, 12.5, 6.25, 3.125: the schedule behind 21 million.", "۵۰، ۲۵، ۱۲٫۵، ۶٫۲۵، ۳٫۱۲۵: برنامه‌ی پشت ۲۱ میلیون."),
    "lesson31": ("Software, hardware or multi-signature: match the wallet to the amount.", "نرم‌افزاری، سخت‌افزاری یا چندامضایی: کیف پول را با مبلغ جور کنیم."),
    "lesson32": ("An account that holds your coins, or a swap from your own wallet.", "حسابی که کوینتان را نگه می‌دارد، یا معامله از کیف پول خودتان."),
    "lesson33": ("Fees on one side, the pool's rebalancing on the other.", "کارمزد در یک طرف، تراز شدن استخر در طرف دیگر."),
    "lesson34": ("An old permission can empty a wallet; check and cancel it.", "یک اجازه‌ی قدیمی می‌تواند کیف پول را خالی کند؛ ببینیم و لغوش کنیم."),
    "lesson35": ("Seven questions that separate science from sales.", "هفت پرسش که علم را از تبلیغ جدا می‌کند."),
    "lesson36": ("How many tokens, who holds them, and when more arrive.", "چند توکن، دست چه کسانی، و کی توکن بیشتر می‌رسد."),
    "lesson37": ("Five numbers on a price site, read together.", "پنج عدد سایت قیمت، کنار هم خوانده‌شده."),
    "lesson38": ("A fixed amount, every month: what it does and does not do.", "مبلغی ثابت، هر ماه: چه می‌کند و چه نمی‌کند."),
    "lesson39": ("Five mistakes of the mind and a habit for each.", "پنج خطای ذهن و یک عادت برای هر کدام."),
    "lesson40": ("What you own, where the return comes from, the main risk.", "مالک چه هستید، بازده از کجا و خطر اصلی چیست."),
    "lesson41": ("Eight fields for every transaction, and no secrets in the sheet.", "هشت ستون برای هر تراکنش، و هیچ رمزی در جدول."),
    "lesson42": ("Collateral instead of a credit check, and the risk of liquidation.", "وثیقه به‌جای اعتبارسنجی، و خطر نقد شدن اجباری."),
    "lesson43": ("A building in a million pieces, and the link that must hold.", "ساختمانی در یک میلیون تکه، و پیوندی که باید محکم بماند."),
    "lesson44": ("The pictures were a fad; proof of ownership was not.", "عکس‌ها مد بودند؛ اثبات مالکیت نه."),
    "lesson45": ("Prove you are over 18 without showing your birth date.", "بالای ۱۸ بودن را ثابت کنید بی‌آن‌که تاریخ تولد را نشان بدهید."),
    "lesson46": ("Shared money, a smart contract and a vote.", "پول مشترک، یک قرارداد هوشمند و یک رأی."),
    "lesson47": ("Why some networks use a lot of power and some very little.", "چرا بعضی شبکه‌ها برق زیادی مصرف می‌کنند و بعضی خیلی کم."),
    "lesson48": ("A car paying a charger by the minute.", "خودرویی که دقیقه‌به‌دقیقه به شارژر پول می‌دهد."),
    "lesson49": ("Three costs between the screen price and yours.", "سه هزینه میان قیمت صفحه و قیمت شما."),
    "lesson50": ("Fifty lessons, one page, a plan to review every year.", "پنجاه درس، یک صفحه، نقشه‌ای برای مرور سالانه."),
}


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.LESSON


def doc(L):
    slug = L["slug"]
    en, fa = L["title"]
    n = max(len(en), int(len(fa) * 1.05))
    size = 78 if n <= 40 else 68 if n <= 52 else 60
    cat = L["badge"][0].split("•")[0].strip().upper()
    markers = "".join(
        f'<marker id="ah-{c[1:]}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
        for c in (INK, SAFFRON, TEAL))
    css = CSS % {"fonts": FONTS.as_uri(), "yekan": YEKAN.as_uri()}
    line_en, line_fa = LINES[slug]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="top"><div class="brand"><img src="{LOGO.as_uri()}" alt="">DITOMAN</div><div class="badge">LESSON {L["number"]} · {html.escape(cat)}</div></div>
<div class="rule"></div><div class="disc"></div>
<svg class="art" viewBox="0 0 480 480"><defs>{markers}</defs>{ART[slug]()}</svg>
<div class="titles"><h1 style="font-size:{size}px">{html.escape(en)}</h1></div>
<div class="fat"><h1 class="fa" style="font-size:{size}px">{html.escape(fa)}</h1></div>
<div class="sub"><p>{html.escape(line_en)}</p><p class="fa">{html.escape(line_fa)}</p></div>
<div class="foot"><span>DITOMAN | TMN · DITOMAN.COM</span><i>Learn · Connect · Evolve</i></div>
</body></html>"""


def main():
    only = set(sys.argv[1:])
    lessons = sorted((load(p) for p in DATA.glob("lesson*.py")), key=lambda L: L["number"])
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": SIZE, "height": SIZE})
        for L in lessons:
            if only and L["slug"] not in only:
                continue
            tmp = ROOT / f'{L["slug"]}-cover.tmp.html'
            tmp.write_text(doc(L), encoding="utf-8")
            pg.goto(tmp.as_uri(), wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(150)
            png = ROOT / f'{L["slug"]}-cover.png'
            pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": SIZE, "height": SIZE})
            tmp.unlink()
            Image.open(png).convert("RGB").save(ROOT / f'{L["slug"]}-cover.jpg', "JPEG", quality=86, optimize=True, progressive=True)
            png.unlink()
            print("cover", L["slug"])
        b.close()


if __name__ == "__main__":
    main()
