#!/usr/bin/env bash
# Smoke test: the bad sample must fail with block hits and every warn rule family must fire.
set -u
cd "$(dirname "$0")/.."
out="$(python3 scripts/voice_lint.py tests/sample-bad.md)"; rc=$?
echo "$out"
fail=0
[ $rc -eq 1 ] || { echo "FAIL: expected exit 1, got $rc"; fail=1; }
for want in 'AI word' 'no em dashes' "it's not X, it's Y" 'mirrored pair' 'label-colon' \
            'meta-narration' 'justifying tail' '"X, not Y" contrast' 'padding adverb'; do
  grep -qF "$want" <<<"$out" || { echo "FAIL: no hit for: $want"; fail=1; }
done
grep -q ':12:' <<<"$out" && { echo "FAIL: code fence was linted"; fail=1; }
echo 'clean prose with no issues.' | python3 scripts/voice_lint.py - || { echo "FAIL: clean text blocked"; fail=1; }
[ $fail -eq 0 ] && echo PASS
exit $fail
