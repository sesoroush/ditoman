# Package: ai-bill-january-2027 (publish on 25 December 2026)

Approved by the manager (SMA) on 24 December 2026: site at 08:00 and Telegram at about 08:15, Lisbon time (UTC that day; 11:30 and 11:45 Tehran), before the midday price report (about 08:50). Not for Instagram.

`payload/` holds the finished files; `apply.py` adds them to whatever main looks like at that moment (one entry in each shared list, nothing replaced); `run.py` does the steps in order and stops when something is not right. This folder never goes to main.

    P=<this folder>; R=<clone of main>
    python3 $P/run.py $R prepare
    python3 $P/run.py $R wait 08:00        # repeat until GO
    python3 $P/run.py $R push-site
    python3 $P/run.py $R live              # repeat until LIVE
    python3 $P/run.py $R wait 08:14        # repeat until GO
    python3 $P/run.py $R push-telegram     # sends once; prints the message ids
    python3 $P/run.py $R status            # changes nothing

The pages in `payload/pages/` were rebuilt on 25 December, 05:16 UTC, with the site's own scripts. "Search upkeep" renews their menu, links and metadata after the push, as for every report.
