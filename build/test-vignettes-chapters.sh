#!/bin/bash
# Runs test-vignettes-all.js one chapter at a time (ONLY=<year>), so no single run hits a timeout as the book grows.
# Usage: build/test-vignettes-chapters.sh [url] [jobs]   (default url http://127.0.0.1:8941/, jobs 3)
# Prints one line per chapter (PASS / FAIL with the failing notes) and exits non-zero if any chapter fails.
URL=${1:-http://127.0.0.1:8941/}; JOBS=${2:-3}
cd "$(dirname "$0")"
YEARS=$(node -e "const s=require('fs').readFileSync('test-vignettes-all.js','utf8');const m=s.match(/for \(const \[y, f\] of (\[\[.*?\]\])\)/);console.log(eval(m[1]).map(x=>x[0]).join(' '))")
TMP=$(mktemp -d)
run(){ ONLY=$1 timeout 900 node test-vignettes-all.js "$URL" > "$TMP/$1.log" 2>&1; if grep -q "^ALL PASS" "$TMP/$1.log"; then echo "PASS $1"; else echo "FAIL $1: $(grep -E '^FAIL|ERRORS \[.+\]' "$TMP/$1.log" | head -5 | tr '\n' ' ')"; fi; }
export -f run; export URL TMP
printf '%s\n' $YEARS | xargs -P "$JOBS" -I{} bash -c 'run {}' | tee "$TMP/summary"
! grep -q '^FAIL' "$TMP/summary"
