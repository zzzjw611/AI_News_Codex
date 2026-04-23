#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

python3 "$REPO_DIR/scripts/preview_brief.py"

cd "$REPO_DIR"
echo "Preview server: http://localhost:8000/dist/brief.html"
python3 -m http.server 8000
