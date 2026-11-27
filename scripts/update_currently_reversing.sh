#!/usr/bin/env bash
# Refresh the two dynamic inline SVGs in README.md:
#   1) zdl --help terminal, where -v, --version shows the last pushed repo
#   2) Currently reversing block, where target/last-touch are live
#
# Both use the SAME upstream fact: the most recently pushed research repo.
# For --version we look at ANY recently pushed repo (production or research),
# since "last repo I pushed code to" is the broader signal.
#
# Markers in README.md:
#   <!--ZDL_HELP_START-->    ...   <!--ZDL_HELP_END-->
#   <!--CURR_REV_START-->    ...   <!--CURR_REV_END-->
#
# Run from the repo root.

set -euo pipefail

OWNER="ZeroDay-Labz"
RESEARCH="Shrike orbi960-research tegra-fuzz kryptos-k4 ZDL-Echo shadowgrav"

# ---- helpers ----------------------------------------------------------------

human_ago() {
  local delta=$1
  if   [ "$delta" -lt 3600   ]; then echo "$(( delta / 60 ))m ago"
  elif [ "$delta" -lt 86400  ]; then echo "$(( delta / 3600 ))h ago"
  elif [ "$delta" -lt 604800 ]; then echo "$(( delta / 86400 ))d ago"
  else                               echo "$(( delta / 604800 ))w ago"
  fi
}

# ---- find latest research repo (for Currently reversing) --------------------

now=$(date +%s)
newest_research=""
newest_research_epoch=0
for repo in $RESEARCH; do
  iso=$(gh api "repos/$OWNER/$repo" --jq '.pushed_at' 2>/dev/null) || continue
  [ -z "$iso" ] && continue
  ep=$(date -d "$iso" +%s 2>/dev/null) || continue
  if [ "$ep" -gt "$newest_research_epoch" ]; then
    newest_research_epoch=$ep
    newest_research=$repo
  fi
done
reversing_ago=""
[ "$newest_research_epoch" -gt 0 ] && reversing_ago=$(human_ago $(( now - newest_research_epoch )))

# ---- find latest pushed owned repo (for --version) --------------------------

# Only owned, non-fork, non-archived; one per line "name<TAB>pushed_at"
newest_any=""
newest_any_epoch=0
while IFS=$'\t' read -r name pushed; do
  [ -z "$name" ] && continue
  # Skip the profile repo itself (self-referential).
  [ "$name" = "$OWNER" ] && continue
  ep=$(date -d "$pushed" +%s 2>/dev/null) || continue
  if [ "$ep" -gt "$newest_any_epoch" ]; then
    newest_any_epoch=$ep
    newest_any=$name
  fi
done < <(gh api --paginate "user/repos?per_page=100&affiliation=owner" \
  --jq '.[] | select(.fork==false and .archived==false) | "\(.name)\t\(.pushed_at)"')

version_ago=""
[ "$newest_any_epoch" -gt 0 ] && version_ago=$(human_ago $(( now - newest_any_epoch )))

echo "research: $newest_research ($reversing_ago)"
echo "version:  $newest_any ($version_ago)"

# ---- regenerate both inline SVGs --------------------------------------------

# Regenerate the two SVG files on disk; README references them via <img>.
python3 -I scripts/make_help_terminal.py "${newest_any:-shipping}" "$version_ago" > /dev/null
python3 -I scripts/make_currently_reversing.py "${newest_research:-}" "${reversing_ago:-}" > /dev/null
echo "assets/zdl-help.svg and assets/currently-reversing.svg regenerated"
