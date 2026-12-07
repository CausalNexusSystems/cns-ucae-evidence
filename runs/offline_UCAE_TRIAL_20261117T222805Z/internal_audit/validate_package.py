#!/usr/bin/env python3
# UCAE M5.9.2 (crate cns-ucae 0.5.92) — CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470
"""Independent validator for a CNS UCAE audit package (Python standard library only).
Recomputes the SHA-256 of every listed file and the Merkle root (SHA-256, 0x01 interior prefix,
odd node paired with itself). No source code or binary is needed.  Usage: python3 validate_package.py"""
import hashlib, os, sys
here = os.path.dirname(os.path.abspath(__file__))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()
def merkle(hexes):
    lv = [bytes.fromhex(x) for x in hexes] or [hashlib.sha256(b"").digest()]
    while len(lv) > 1:
        if len(lv) % 2: lv.append(lv[-1])
        lv = [hashlib.sha256(b"\x01" + lv[i] + lv[i + 1]).digest() for i in range(0, len(lv), 2)]
    return lv[0].hex()
rows = [l.rstrip("\n").split(",", 1) for l in open(os.path.join(here, "package_files_sha256.csv")) if l.strip() and not l.startswith(("sha256,", "#"))]
bad = [rel for h, rel in rows if not os.path.isfile(os.path.join(here, rel)) or sha(os.path.join(here, rel)) != h]
root = merkle([h for h, _ in rows])
want = open(os.path.join(here, "package_merkle_root.txt")).read().split()[-1]
print(f"files checked: {len(rows)}  altered/missing: {len(bad)}")
print(f"package Merkle root: {root}  ({'MATCH' if root == want else 'MISMATCH'})")
ok = not bad and root == want
print("VALIDATION_STATUS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
