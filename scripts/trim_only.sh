#!/usr/bin/env bash
# Search upkeep could not save its pages because a report was published meanwhile (on a busy day that can go on for
# hours). The list of files the site leaves out (_config.yml, scripts/pages_trim.py) is then made again on the newest
# main and saved alone, so the published site does not grow over its limit while the pages wait. Takes about a minute.
# Only for the runner: it throws away everything that is not committed on origin/main. Never fails the run.
[ -n "${GITHUB_ACTIONS:-}" ] || { echo "only for the workflow: this drops every local change"; exit 1; }
for i in 1 2 3; do
  git fetch -q origin main && git reset -q --hard origin/main && git clean -fdq || break
  timeout 400 python3 scripts/pages_trim.py || break
  git diff --quiet -- _config.yml && { echo "site list: already right"; exit 0; }
  git commit -q -m "Published site: list of files no page shows (pages follow with the next upkeep)" -- _config.yml
  git push -q origin HEAD:main && { echo "site list: saved alone"; exit 0; }
  sleep 5
done
echo "::warning title=Site list not saved::the next upkeep run makes it again"
exit 0
