#!/usr/bin/env bash
# Builds dist/festive.plugin: a zip of the plugin with .claude-plugin/ at its top.
# Run from anywhere:  bash scripts/package.sh
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT

mkdir -p "$stage/festive" "$root/dist"
cp -R "$root/.claude-plugin" "$root/hooks" "$root/README.md" "$stage/festive/"
# Leave out what the engine generates for editors, and the marketplace listing.
rm -rf "$stage/festive/.claude-plugin/types" "$stage/festive/.claude-plugin/marketplace.json"
# Point the README's images at GitHub, since docs/ is not in the package.
sed -i.bak 's#(docs/#(https://raw.githubusercontent.com/imparoj/claude-festive-theme/main/docs/#g' "$stage/festive/README.md"
rm -f "$stage/festive/README.md.bak"

rm -f "$root/dist/festive.plugin"
(cd "$stage/festive" && zip -qr -X "$root/dist/festive.plugin" .)
echo "Built dist/festive.plugin"
