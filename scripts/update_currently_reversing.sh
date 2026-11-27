#!/usr/bin/env bash
# Replace the <!--START_SECTION:currently-reversing--> ... END block in README
# with a line showing the most recently touched research repo and how long ago.
#
# Run from the repo root. The GitHub Actions workflow calls this with a token
# in $GH_TOKEN; locally you need `gh auth login` already done.

set -euo pipefail

OWNER="ZeroDay-Labz"
RESEARCH="Shrike orbi960-research tegra-fuzz kryptos-k4 ZDL-Echo shadowgrav"

newest_repo=""
newest_iso=""
newest_epoch=0

for repo in $RESEARCH; do
  iso=$(gh api "repos/$OWNER/$repo" --jq '.pushed_at' 2>/dev/null) || continue
  [ -z "$iso" ] && continue
  ep=$(date -d "$iso" +%s 2>/dev/null) || continue
  if [ "$ep" -gt "$newest_epoch" ]; then
    newest_epoch=$ep
    newest_iso=$iso
    newest_repo=$repo
  fi
done

if [ -z "$newest_repo" ]; then
  echo "no research repos found" >&2
  exit 0
fi

now=$(date +%s)
delta=$(( now - newest_epoch ))
if   [ "$delta" -lt 3600   ]; then ago="$(( delta / 60 ))m ago"
elif [ "$delta" -lt 86400  ]; then ago="$(( delta / 3600 ))h ago"
elif [ "$delta" -lt 604800 ]; then ago="$(( delta / 86400 ))d ago"
else                               ago="$(( delta / 604800 ))w ago"
fi

block=$(cat <<EOF
<!--START_SECTION:currently-reversing-->
> \`target\`     **[${newest_repo}](https://github.com/${OWNER}/${newest_repo})**
> \`last touch\` ${ago}
> \`status\`     active
<!--END_SECTION:currently-reversing-->
EOF
)

# In-place replace, portable sed-free Python because macOS/BSD sed differs
python3 -I - "$block" <<'PY'
import re, sys, pathlib
block = sys.argv[1]
p = pathlib.Path("README.md")
text = p.read_text(encoding="utf-8")
pattern = re.compile(
    r"<!--START_SECTION:currently-reversing-->.*?<!--END_SECTION:currently-reversing-->",
    re.DOTALL,
)
if not pattern.search(text):
    print("markers not found in README.md", file=sys.stderr)
    sys.exit(1)
p.write_text(pattern.sub(block, text), encoding="utf-8")
print("updated", flush=True)
PY
