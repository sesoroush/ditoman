"""After a publish: is the newly published article the lead of the home page? (automatic home page, 17 Dec 2026)

    python3 scripts/home_check.py [--since <commit>] [--expect page.html]

Reads the built index.html and index.en.html (the lead, the three picks and "تازه‌ها") and checks:
  - the lead is the newest published article (home_feed.lead), in Persian and in English;
  - no story is shown twice among the lead, the picks and "تازه‌ها";
  - with --since: every article added since that commit (a page with an editorial cover, or a page a Telegram post
    links to) is on the home page, and the newest of them is the lead, unless an editor's pin or "not_lead" in
    data/front.json says otherwise (then it is said, not failed);
  - with --expect: that page is the lead.
Problems are written as warnings to the run summary (GitHub Actions) and the exit code is 1.
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import home_feed  # noqa: E402

SUMMARY = os.environ.get("GITHUB_STEP_SUMMARY")


def say(lines):
    for line in lines:
        print(line)
    if SUMMARY:
        with open(SUMMARY, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def shown(name):
    """(lead, picks, latest) page names on a built home page (English links are read as their Persian page)."""
    src = (ROOT / name).read_text(encoding="utf-8")
    base = lambda h: re.sub(r"\.en\.html$", ".html", h)
    # a card is either a link (<a class="ld-main" href=...>) or, since 17 Dec 2026, a box whose headline link
    # (<a class="dm-go" href=...>) is stretched over it, so the category label can be its own link
    go = lambda part: re.findall(r'<a class="dm-go" href="([^"]+)"', part)
    m = re.search(r'<a class="ld-main" href="([^"]+)"', src)
    i0 = src.find('class="ld-main')
    lead_go = go(src[i0:src.find('class="ld-picks"', i0)]) if i0 >= 0 else []
    lead = base(m.group(1)) if m else (base(lead_go[0]) if lead_go else None)
    picks_html = src[src.find('class="ld-picks"'):src.find("</section>", src.find('class="ld-picks"'))]
    picks = [base(h) for h in re.findall(r'<a class="ld-row" href="([^"]+)"', picks_html)] or [base(h) for h in go(picks_html)]
    i = src.find('id="latest"')
    track = src[i:src.find("</section>", i)] if i >= 0 else ""
    latest = [base(h) for h in re.findall(r'<a class="fp-card[^"]*"[^>]*href="([^"]+)"', track)] or [base(h) for h in go(track)] or \
        [base(h) for h in re.findall(r'href="([a-z0-9-]+(?:\.en)?\.html)"', track) if not h.startswith("posts")]
    return lead, picks, latest


def added_since(commit):
    """Persian pages added to the site since a commit."""
    out = subprocess.run(["git", "diff", "--diff-filter=A", "--name-only", f"{commit}..HEAD", "--", "*.html"],
                         cwd=ROOT, capture_output=True, text=True).stdout.split()
    return [n for n in out if "/" not in n and not n.endswith(home_feed.OTHER)]


def told_on_telegram(name):
    slug = name[:-5]
    return any(slug in p.read_text(encoding="utf-8", errors="ignore") for p in (ROOT / "telegram").glob("*.md"))


def main():
    args = sys.argv[1:]
    since = args[args.index("--since") + 1] if "--since" in args else ""
    expect = args[args.index("--expect") + 1] if "--expect" in args else ""
    if since and set(since) == {"0"}:
        since = ""   # the first push of a branch has no "before"
    import build_front as F
    pool = home_feed.pool(F.load(), F.published_at, F.valid_image, F.desk_of)
    stories = [x for x in pool if x["k"] == "story" and x["desk"] != "library"]
    main_, picks, why = home_feed.lead(stories)
    problems, notes = [], []

    for page in ("index.html", "index.en.html"):
        lead, shown_picks, latest = shown(page)
        if lead != (main_ and main_["u"]):
            problems.append(f"{page}: the lead is {lead}, but the newest article is {main_ and main_['u']}")
        if shown_picks != [x["u"] for x in picks]:
            problems.append(f"{page}: the picks are {shown_picks}, expected {[x['u'] for x in picks]}")
        seen = [lead] + shown_picks + latest
        dup = sorted({u for u in seen if u and seen.count(u) > 1})
        if dup:
            problems.append(f"{page}: shown twice: {dup}")

    if since:
        in_pool = {x["u"]: x for x in stories}
        new = [n for n in added_since(since)
               if (ROOT / "editorial" / n[:-5]).is_dir() or told_on_telegram(n)]
        for n in new:
            if n not in in_pool:
                problems.append(f"{n} was published but is not on the home page (no valid cover in editorial/{n[:-5]}/, "
                                f"a lesson or book page, noindex, or in image_quarantine)")
        newest = max((in_pool[n] for n in new if n in in_pool), key=lambda x: x["pub"], default=None)
        if newest and main_ and newest["u"] != main_["u"]:
            if newest["u"] in set(home_feed.front_config().get("not_lead", [])):
                notes.append(f"{newest['u']} is in not_lead (data/front.json), so it is not the lead")
            elif why.startswith("pinned"):
                notes.append(f"{newest['u']} is not the lead: {main_['u']} is {why} (data/front.json)")
            elif newest["pub"] < main_["pub"]:
                notes.append(f"{newest['u']} is not the lead: {main_['u']} was published later")
            else:
                problems.append(f"{newest['u']} was just published but the lead is {main_['u']}")
        if new:
            notes.append(f"published since {since[:8]}: {', '.join(new)}")
    if expect and (not main_ or main_["u"] != expect):
        problems.append(f"expected lead {expect}, but the lead is {main_ and main_['u']}")

    pick_names = ", ".join("`" + x["u"] + "`" for x in picks)
    say(["### Home page", f"Lead: `{main_ and main_['u']}` ({why}); picks: {pick_names}"]
        + [f"- {n}" for n in notes])
    if problems:
        for p in problems:
            print(f"::warning title=Home page check failed::{p}")
        say(["### ⚠️ Home page check failed"] + [f"- {p}" for p in problems])
        sys.exit(1)
    say(["Home page check passed."])


if __name__ == "__main__":
    main()
