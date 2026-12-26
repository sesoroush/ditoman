"""The icon family of the financial tools: a dark turquoise tile, white shapes, turquoise for the money or the answer,
saffron for what needs care (25 Dec 2026; the same family as the Telegram picture social/ditoman-ten-tools/tg.jpg).
Drawn on a 100 x 100 grid; no text inside, so every language uses the same files."""
N, W, G, R, M = "#0f2a2f", "#ffffff", "#57d9c7", "#ffd000", "#7fa3a3"


def _arch(x, y, w, h, b):
    q = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    return (f"M{q(x)} {b}V{q(y+h)}C{q(x)} {q(y+h*.42)} {q(x+w*.28)} {q(y+h*.22)} {q(x+w/2)} {q(y)}"
            f"C{q(x+w*.72)} {q(y+h*.22)} {q(x+w)} {q(y+h*.42)} {q(x+w)} {q(y+h)}V{b}z")


def p(d, fill): return f'<path d="{d}" fill="{fill}"/>'
def s(d, c, w=5.5): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def c(x, y, r, fill, ring=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"' + (f' stroke="{N}" stroke-width="{ring}"' if ring else "") + "/>"


ICONS = {
    "currency-converter": c(35, 38, 25, W) + s("M43 30q-8-6-14-1t6 9 7 9-14 1M35 23v30", N, 5) + c(66, 65, 25, G, 4) + s("M57 60v4q0 8 9 8t9-8v-4M62 52h.1M70 52h.1", N, 5),
    "gold-calculator": s("M50 41a25 25 0 1 0 .1 0", W, 9) + p("M36 12h28l9 11-23 24-23-24z", G) + s("M27 23h46M43 13l-4 10 11 23M57 13l4 10-11 23", N, 3),
    "coin-bubble-calculator": s("M50 8a42 42 0 1 0 .1 0", G, 5) + s("M22 38q6-14 19-18", W, 5) + c(50, 54, 21, W) + s("M50 44v20M44 49h9q5 0 5 5t-5 5h-9", N, 5),
    "gold-unit-converter": p("M36 17h28l7 27H29z", G) + s("M42 33h16", N, 5) + p("M16 50h26l7 30H9zM58 50h26l7 30H51z", W) + s("M21 68h16M63 68h16", N, 5),
    "remittance-calculator": s("M15 36h62M63 21l16 15-16 15", G, 9) + s("M85 66H23M37 51.500L21 66l16 14.500", W, 9),
    "loan-calculator": p("M50 10a40 40 0 1 0 40 40H70a20 20 0 1 1-20-20z", W) + p("M56 4a40 40 0 0 1 40 40H76a20 20 0 0 0-20-20z", G) + c(50, 50, 6, R),
    "deposit-calculator": p("M10 70h22v14H10zM39 52h22v14H39zM39 70h22v14H39zM68 34h22v14H68zM68 52h22v14H68zM68 70h22v14H68z", W) + p("M10 52h22v14H10zM39 34h22v14H39zM68 16h22v14H68z", G),
    "rent-deposit-calculator": p("M50 10L90 44v6H80v36H20V50H10v-6z", W) + p("M41 86V60h18v26z", G) + c(50, 42, 6, R),
    "inflation-calculator": c(29, 47, 21, W) + s("M29 37v20", N) + c(65, 55, 13, M) + s("M65 49v12", N, 4) + c(88, 61.5, 6.5, R) + s("M8 78h87", W, 5),
    "installment-calculator": p("M12 18h36l42 42-30 30-48-48z", W) + c(26, 32, 5.5, N) + s("M66 45L46 71", N) + c(47, 51, 6.5, R, 2.5) + c(65, 65, 6.5, R, 2.5),
    "savings-goal-calculator": p("M14 84V68h18V54h18V40h36v44z", W) + s("M68 42V12", W, 5) + p("M70.500 12h20l-6 8 6 8h-20z", G),
    "salary-tax-calculator": p("M18 10h44l20 20v60H18z", W) + p("M62 10v20h20z", M) + s("M61 46L39 74", N) + c(40, 50, 7, R, 2.5) + c(60, 70, 7, R, 2.5),
    "payroll-calculator": p("M25 13h50v74l-8.330-6-8.330 6-8.340-6-8.330 6-8.330-6-8.340 6z", W) + s("M35 28h30", N) + s("M35 41h18", R) + f'<rect x="33" y="53" width="34" height="14" fill="{G}" stroke="{N}" stroke-width="3"/>',
    "eidi-severance-calculator": c(50, 34, 19, G) + s("M50 25v18", N, 5) + p("M16 44l34 21 34-21v40H16z", W) + s("M16 84l26-23M84 84L58 61", N, 3.5),
    "trade-calculator": s("M22 28v52M50 14v56M78 10v50", M, 5) + p("M13 40h18v30H13zM69 18h18v30H69z", G) + p("M41 28h18v30H41z", R) + s("M8 88h84", W, 5),
    "capital-increase-calculator": p("M16 58h18v26H16zM41 58h18v26H41zM66 58h18v26H66z", W) + p("M41 41h18v13H41zM66 18h18v36H66z", G),
    "treasury-yield-calculator": p("M4 33h92v9H4zM8 45h11v30H8zM81 45h11v30H81zM22 45h8v30h-8zM70 45h8v30h-8z", W) + p("M27 5h46v28H27zM33 33h34v42H33z", W)
        + c(50, 20, 11.5, G, 3) + s("M50 14v12", N, 4) + p(_arch(38.5, 38, 23, 17, 75), N) + p(_arch(43.5, 50, 13, 10, 75), G) + p("M4 78h92v6H4zM0 87h100v6H0z", M),
    "number-to-words": p("M10 16h80v50H50L32 84V66H10z", W) + s("M22 32h44M22 48h28", N, 6) + c(76, 48, 6, G),
    "import-cost-calculator": p("M6 62h88L82 86H18z", W) + p("M20 40h18v18H20z", G) + p("M42 40h18v18H42zM42 18h18v18H42z", W) + p("M64 40h18v18H64z", R) + s("M4 94h92", M, 5),
    "cheque-date-calculator": p("M8 25h70l14 14v38H8z", W) + p("M78 25v14h14z", M) + s("M19 40h38M19 52h22", N) + s("M48 66q5-14 10-3t8-3 8 3h9", R),
    "prices.html": s("M8 72l22-24 18 14 36-40", G, 8) + p("M64 14h26v26z", G) + s("M8 88h84", W, 5),
    "prices.html#when": c(50, 50, 39, W) + s("M50 26v25l17 12", N, 7) + c(50, 50, 5, G),
    "prices.html#profit": s("M50 14v68M18 26h64M30 86h40", W, 6) + p("M4 58l14-30 14 30a14 9 0 0 1-28 0z", G) + p("M68 58l14-30 14 30a14 9 0 0 1-28 0z", R),
    "prices.html#compare": s("M8 70l24-18 22 8 38-34", G, 7) + s("M8 36l24 14 22-24 38 34", R, 7) + s("M8 88h84", W, 5),
    "calendar.html": p("M12 20h76v68H12z", W) + p("M12 20h76v18H12z", G) + s("M32 10v18M68 10v18", W, 7) + p("M24 48h14v12H24zM44 48h14v12H44zM24 66h14v12H24z", M) + p("M64 66h14v12H64z", R),
    "bourse.html": p("M8 88V44h20v44zM40 88V24h20v64z", W) + p("M72 88V8h20v80z", G) + s("M15 54h6M15 66h6M47 36h6M47 48h6M47 60h6M79 22h6M79 34h6M79 46h6M79 58h6", N, 4),
}


def tile(key):
    return (f'<svg class="tl-i" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="14" fill="{N}"/>'
            f'<g transform="translate(9 9) scale(.82)" stroke-linecap="butt" stroke-linejoin="miter">{ICONS[key]}</g></svg>')
