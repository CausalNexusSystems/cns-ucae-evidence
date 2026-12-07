#!/usr/bin/env bash
# Verifies the whole public package (Python 3 standard library only; the OpenTimestamps client is optional).
set -u
cd "$(dirname "$0")/.." || exit 1
status=0
echo "== 1. Each run package: file hashes and package Merkle root"
for r in runs/*/; do echo "-- $r"; (cd "$r" && bash verify_package.sh) || status=1; done
echo "== 2. Same results seal with and without network"
a=$(grep -h '^results_seal:' runs/online_*/seal/run_seal.txt | awk '{print $2}')
b=$(grep -h '^results_seal:' runs/offline_*/seal/run_seal.txt | awk '{print $2}')
echo "online  $a"; echo "offline $b"
if [ -n "$a" ] && [ "$a" = "$b" ]; then echo "RESULTS_SEAL MATCH"; else echo "RESULTS_SEAL MISMATCH"; status=1; fi
echo "== 3. Every file is part of the record sealed on 2026-11-17"
python3 tools/verify_inclusion.py || status=1
echo "== 4. Release checksums"
if command -v shasum >/dev/null; then shasum -a 256 -c RELEASE_SHA256SUMS.txt --quiet && echo "RELEASE_SHA256SUMS OK" || status=1
else sha256sum -c RELEASE_SHA256SUMS.txt --quiet && echo "RELEASE_SHA256SUMS OK" || status=1; fi
echo "== 5. Bitcoin timestamp of the record root (optional: pip install opentimestamps-client)"
if command -v ots >/dev/null; then ots verify timestamp/UCAE-SEAL-0017_ROOTS.txt.ots || status=1
else echo "ots client not installed: skipped (see VERIFY.md)"; fi
[ $status -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $status
