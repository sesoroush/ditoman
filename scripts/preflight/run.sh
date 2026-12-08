#!/usr/bin/env bash
# Usage: bash scripts/preflight/run.sh BASE CANDIDATE /absolute/new-results-directory
# Run from the full git checkout. All application code executes in offline containers.
set -euo pipefail
repo=$(git rev-parse --show-toplevel)
cd "$repo"
harness=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
base=$(git rev-parse --verify "${1:?base ref}^{commit}")
head=$(git rev-parse --verify "${2:?candidate ref}^{commit}")
results=$(realpath -m "${3:?new results directory}")
[[ "$(git rev-parse --is-shallow-repository)" == false ]]
case "$results/" in "$repo/"*) echo 'Results must be outside the repository'; exit 2;; esac
mkdir "$results"
tmp=$(mktemp -d)
work="$tmp/source"
cleanup() {
    git worktree remove --force "$work" 2>/dev/null || true
    rm -rf -- "$tmp"
}
trap cleanup EXIT
candidate=$head
if ! git merge-base --is-ancestor "$base" "$head"; then
    # A conflict exits before either branch is touched.
    tree=$(git merge-tree --write-tree "$base" "$head")
    candidate=$(git -c user.name='Preflight' -c user.email='qa@localhost' commit-tree "$tree" -p "$base" -p "$head" -m 'Disposable preflight merge')
fi
printf 'base %s\nhead %s\ncandidate %s\n' "$base" "$head" "$candidate"
mapfile -d '' -t pages < <(git diff --name-only -z --diff-filter=AMR "$base" "$candidate" -- '*.html')
pages_image='ghcr.io/actions/jekyll-build-pages@sha256:6791ebfd912185ed59bfb5fb102664fa872496b79f87ff8b9cfba292a7345041'
docker pull "$pages_image"
docker build -t ditoman-preflight - < "$harness/Dockerfile"
# Docker may copy a private upstream DNS address into a network=none namespace.
# Ruby's metadata plugin expects an ordinary offline DNS miss, not an unroutable upstream.
printf 'nameserver 127.0.0.1\noptions attempts:1 timeout:1\n' > "$tmp/resolv.conf"
common=(--rm --network none -v "$tmp/resolv.conf:/etc/resolv.conf:ro" --read-only --cap-drop ALL --security-opt no-new-privileges
        --user "$(id -u):$(id -g)" --shm-size=512m --tmpfs /tmp:rw,exec,nosuid,size=1g)
gitdir=$(git rev-parse --path-format=absolute --git-common-dir)
for side in base candidate; do
    rev=$base
    if [[ $side == candidate ]]; then rev=$candidate; fi
    git -c core.hooksPath=/dev/null worktree add --quiet --detach "$work" "$rev"
    output="$results/$side"
    mkdir -p "$output" "$tmp/site"
    app=(docker run "${common[@]}" -v "$gitdir:$gitdir:ro" -v "$work:$work"
         -v "$harness:/qa:ro" -v "$output:/out" -v "$tmp/site:/site:ro" -w "$work"
         -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e 'GIT_CONFIG_VALUE_0=*' ditoman-preflight)
    "${app[@]}" bash /qa/build.sh /out
    if [[ $side == candidate ]]; then
        "${app[@]}" python3 scripts/image_quality.py "$base"
        "${app[@]}" python3 scripts/audit_editorial_images.py --gate "$base"
    fi
    python3 "$harness/pages_config.py" "$work" "$tmp/pages-config.yml"
    docker run "${common[@]}" -e HOME=/tmp -e GITHUB_REPOSITORY=sesoroush/ditoman \
        -e GITHUB_WORKSPACE=/github/workspace -e INPUT_SOURCE=source -e INPUT_DESTINATION=output \
        -e INPUT_BUILD_REVISION="$rev" -e INPUT_VERBOSE=false -e INPUT_FUTURE=false \
        -v "$work:/github/workspace/source:ro" -v "$tmp/pages-config.yml:/github/workspace/source/_config.yml:ro" \
        -v "$tmp/site:/github/workspace/output" "$pages_image"
    "${app[@]}" python3 /qa/inspect_build.py /site /out "${pages[@]}"
    "${app[@]}" python3 /qa/audit.py /site /out
    "${app[@]}" python3 /qa/browser.py /site /out "${pages[@]}"
    git worktree remove --force "$work"
    rm -rf -- "$tmp/site"
done
docker run "${common[@]}" -v "$harness:/qa:ro" -v "$results:/results" ditoman-preflight \
    python3 /qa/compare.py /results/base /results/candidate
