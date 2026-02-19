#!/bin/bash
#
# Build the 1689 Baptist Confession of Faith PDF using Pandoc.
#
# Usage: ./build.sh
#
# Requires: Python 3.11+, Pandoc, XeLaTeX
#

set -euo pipefail
cd "$(dirname "$0")"

mkdir -p dist

echo "Converting TOML to Markdown..."
python3 toml_to_markdown.py -s src -o dist/1689-confession.md

echo "Running Pandoc (Markdown -> PDF via XeLaTeX)..."
pandoc dist/1689-confession.md \
    --template=templates/confession.latex \
    --pdf-engine=xelatex \
    --toc \
    --toc-depth=1 \
    -o dist/1689-confession.pdf

echo "Done: dist/1689-confession.pdf"
