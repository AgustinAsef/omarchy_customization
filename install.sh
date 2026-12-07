#!/usr/bin/env bash
# Symlink the repo's customizations into place and reload Nautilus.
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/.local/share/nautilus-python/extensions"
mkdir -p "$dest"
ln -sfn "$repo/nautilus/extensions/open_in_terminal.py" "$dest/open_in_terminal.py"
nautilus -q 2>/dev/null || true
echo "Installed: $dest/open_in_terminal.py"
