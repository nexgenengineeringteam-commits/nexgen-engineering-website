#!/bin/sh
# Rebuild the site: needs Python 3 with Pillow, Node, and `npm i three@0.188 esbuild` in this folder.
set -e; cd "$(dirname "$0")"
npx esbuild js/model.js --bundle --minify --format=esm --outfile=../js/model.js --legal-comments=inline
npx esbuild js/site.js --minify --outfile=../js/site.js
python3 build.py
