#!/usr/bin/env python3
"""Record one paid learn-and-earn reward in learn-earn-ledger.json (the counter on learn-earn.html reads it).

  python3 scripts/learn_earn_add.py WALLET CODE TX DATE        record a payment (DATE as 2026-12-24)
  python3 scripts/learn_earn_add.py --status                   how many are paid, and what the next person receives

It refuses a code that does not belong to the wallet, a wallet or transaction already in the ledger, and a stage
whose reward has not been decided yet. No name or wallet is stored: the code is a fingerprint of the wallet.
It does not look at the blockchain: open the transaction on BscScan before recording it."""
import datetime, hashlib, json, pathlib, re, sys

FILE = pathlib.Path(__file__).resolve().parent.parent / "learn-earn-ledger.json"
SALT = "ditoman-learn-earn-1|"  # same as CONFIG.salt in learn-earn.js


def code_for(wallet):
    h = hashlib.sha256((SALT + wallet.lower()).encode()).hexdigest().upper()
    return f"DTM-{h[:4]}-{h[4:8]}"


def stage_for(d, n):
    return next(s for s in d["stages"] if s["from"] <= n and (s["to"] is None or n <= s["to"]))


def main(a):
    d = json.loads(FILE.read_text(encoding="utf-8"))
    n = len(d["payouts"]) + 1
    st = stage_for(d, n)
    if a == ["--status"]:
        amount = f'{st["tmn"]:,} TMN' if st["tmn"] else "NOT DECIDED YET"
        left = f'{st["to"] - n + 1} places left in this stage' if st["to"] else "open stage"
        return print(f"paid: {n - 1} | next is no. {n}: {amount} | {left}")
    if len(a) != 4:
        sys.exit(__doc__)
    wallet, code, tx, date = a[0], a[1].upper(), a[2].lower(), a[3]
    if not re.fullmatch(r"0x[0-9a-fA-F]{40}", wallet): sys.exit("wallet address is not valid")
    if code_for(wallet) != code: sys.exit(f"code does not belong to this wallet (expected {code_for(wallet)})")
    if not re.fullmatch(r"0x[0-9a-f]{64}", tx): sys.exit("transaction hash is not valid")
    datetime.date.fromisoformat(date)
    if any(p["code"] == code for p in d["payouts"]): sys.exit("this wallet has already been rewarded")
    if any(p["tx"] == tx for p in d["payouts"]): sys.exit("this transaction is already recorded")
    if not st["tmn"]: sys.exit(f"reward for person {n} is not decided: set it in 'stages' first")
    d["payouts"].append({"n": n, "date": date, "tmn": st["tmn"], "code": code, "tx": tx})
    rows = lambda k: ",\n".join("    " + json.dumps(x).replace("{", "{ ").replace("}", " }") for x in d[k])
    FILE.write_text('{\n  "stages": [\n' + rows("stages") + '\n  ],\n  "payouts": [\n' + rows("payouts") + "\n  ]\n}\n", encoding="utf-8")
    print(f'recorded no. {n}: {st["tmn"]:,} TMN')


main(sys.argv[1:])
