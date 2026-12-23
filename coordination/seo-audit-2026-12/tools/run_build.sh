#!/usr/bin/env bash
# Usage: run_build.sh WORKTREE OUTDIR [light|full]   -- runs the Search upkeep chain (seo.yml order) inside a disposable worktree
set -uo pipefail
wt=${1:?worktree}; out=${2:?outdir}; mode=${3:-light}
mkdir -p "$out"; cd "$wt"
export PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 TZ=UTC
git rev-parse HEAD > "$out/revision"
step() { # name, command...
  local name=$1; shift
  local t0=$(date +%s)
  if "$@" > "$out/$name.log" 2>&1; then echo "ok   $name $(( $(date +%s)-t0 ))s  $(tail -1 "$out/$name.log" | cut -c1-160)"
  else echo "FAIL $name $(( $(date +%s)-t0 ))s"; tail -25 "$out/$name.log"; return 1; fi
}
step build_markets_atlas python3 scripts/build_markets_atlas.py || exit 1
step build_chrome python3 scripts/build_chrome.py || exit 1
step build_nav python3 scripts/build_nav.py || exit 1
step build_authors python3 scripts/build_authors.py || exit 1
step build_en_pages python3 scripts/build_en_pages.py || exit 1
step build_ar_pages python3 scripts/build_ar_pages.py || exit 1
step build_lang_pages python3 scripts/build_lang_pages.py || exit 1
step build_seo python3 scripts/build_seo.py || exit 1
step make_thumbs python3 scripts/make_thumbs.py || exit 1
step build_search python3 scripts/build_search.py || exit 1
if [ "$mode" = full ]; then step build_links python3 scripts/build_links.py || exit 1; else step build_links python3 scripts/build_links.py --light || exit 1; fi
step section_index python3 scripts/section_index.py || echo "section index skipped"
step pages_trim python3 scripts/pages_trim.py || exit 1
step audit_editorial_images python3 scripts/audit_editorial_images.py || exit 1
step seo_check python3 scripts/seo/check.py || exit 1
step publish_check python3 scripts/publish_check.py || true
git status --porcelain > "$out/regenerated-files.txt"
echo "changed files: $(wc -l < "$out/regenerated-files.txt")"
