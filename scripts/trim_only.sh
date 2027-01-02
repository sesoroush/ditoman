#!/usr/bin/env bash
# Search upkeep could not save its pages because a report was published meanwhile (on a busy day that can go on for
# hours). Two small things are then done again on the newest main and saved alone, in about two minutes: the pages ask
# the media site for the moved pictures (media_site.py apply), and the list of files the site leaves out is made
# (pages_trim.py), so the published site does not grow over its limit while the rest waits. In this order: a page that
# still has old addresses would bring its pictures back into the published site (2 Jan 2027: 1,084 MB instead of 940).
# Only for the runner: it throws away everything that is not committed on origin/main. Never fails the run.
[ -n "${GITHUB_ACTIONS:-}" ] || { echo "only for the workflow: this drops every local change"; exit 1; }
for i in 1 2 3; do
  git fetch -q origin main && git reset -q --hard origin/main && git clean -fdq || break
  timeout 300 python3 scripts/media_site.py apply && timeout 400 python3 scripts/pages_trim.py || break
  git diff --quiet && { echo "site size: nothing to save"; exit 0; }
  git commit -q -a -m "Site size: picture addresses and the list of files no page shows (the rest follows with the next upkeep)"
  git push -q origin HEAD:main && { echo "site size: saved alone"; exit 0; }
  sleep 5
done
echo "::warning title=Site size not saved::the next upkeep run makes it again"
exit 0
