#!/usr/bin/env bash
# Run only in a disposable checkout, with external network disabled by the caller.
set -euo pipefail
# The language builders assign shared missing strings to the first visited page in a set.
export PYTHONHASHSEED=0
out=${1:?absolute results directory required}
[[ "$(git rev-parse --is-shallow-repository)" == false ]]
git rev-parse HEAD > "$out/revision"
# The harness also rebuilds the comparison base, which may predate the atlas.
if [[ -f scripts/build_markets_atlas.py ]]; then
    python3 scripts/build_markets_atlas.py > "$out/build_markets_atlas.log" 2>&1 || { tail -30 "$out/build_markets_atlas.log"; exit 1; }
    tail -1 "$out/build_markets_atlas.log"
fi
for script in build_chrome build_nav build_authors build_en_pages build_ar_pages build_lang_pages build_seo make_thumbs build_search build_links audit_editorial_images seo/check; do
    echo "Building $script"
    python3 "scripts/$script.py" > "$out/${script//\//-}.log" 2>&1 || { tail -30 "$out/${script//\//-}.log"; exit 1; }
    tail -1 "$out/${script//\//-}.log"
done
# This no-argument invocation only reads the local post files and writes a diagnostic JSON.
python3 scripts/publish_check.py > "$out/publish-check.log" 2>&1 || { rc=$?; echo "publish-check diagnostic exit $rc"; }
git diff --name-only > "$out/regenerated-files.txt"
