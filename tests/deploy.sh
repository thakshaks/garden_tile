#!/usr/bin/env bash
# Isolated release state tests. No SSH, Docker or network access.
set -euo pipefail
script="$PWD/infra/deploy.sh"
HOME=$(mktemp -d)
export HOME
trap 'rm -rf "$HOME"' EXIT
root="$HOME/garden-tile"
mkdir -p "$root/shared/tls"
printf 'PUBLIC_HOST=ci.example.org\n' > "$root/shared/.env.production"
echo fixture > "$root/shared/tls/fullchain.pem"
echo fixture > "$root/shared/tls/privkey.pem"
docker() {
  echo "$*" >> "$HOME/commands"
}
curl() {
  [[ ! -e "$HOME/fail" ]] || { rm "$HOME/fail"; return 1; }
}
export -f docker curl
release() {
  local dir="$root/releases/$1"
  mkdir -p "$dir/infra"
  (cd "$dir" && bash "$script")
}
first=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-1-1
second=bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb-2-1
release "$first"
[[ $(readlink "$root/current") == "$root/releases/$first" ]]
touch "$HOME/fail"
if release "$second"; then exit 1; fi
[[ $(readlink "$root/current") == "$root/releases/$first" ]]
grep -F "$second/images.json up" "$HOME/commands"
[[ $(grep -Fc "$first/images.json up" "$HOME/commands") == 2 ]]
echo 'PASS first release, failed HTTPS check and previous release restoration'
