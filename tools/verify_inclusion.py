#!/usr/bin/env python3
"""Checks that every file under runs/ is part of the record sealed on 2026-11-17 (UCAE-SEAL-0017).
Python 3 standard library only.  Usage (from the repository root):  python3 tools/verify_inclusion.py

For each file it recomputes the SHA-256, the leaf of the sealed record and an RFC 9162 inclusion proof up to
the record root printed in timestamp/UCAE-SEAL-0017_ROOTS.txt. That file is timestamped in Bitcoin by
timestamp/UCAE-SEAL-0017_ROOTS.txt.ots (check it with: ots verify timestamp/UCAE-SEAL-0017_ROOTS.txt.ots).

Leaf data  d = SHA-256(0x00 || sealed_path || 0x00 || file_sha256)   (file_sha256 as 32 raw bytes)
Leaf hash    = SHA-256(0x00 || d);  node = SHA-256(0x01 || left || right)   (RFC 6962 / RFC 9162)."""
import hashlib, json, os, sys
H = lambda b: hashlib.sha256(b).digest()
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def verify(index, size, leaf_hash, path, root):            # RFC 9162, section 2.1.3.2
    if index >= size: return False
    fn, sn, r = index, size - 1, leaf_hash
    for p in path:
        if sn == 0: return False
        if fn & 1 or fn == sn:
            r = H(b"\x01" + p + r)
            if not fn & 1:
                while not fn & 1 and fn != 0:
                    fn >>= 1; sn >>= 1
        else:
            r = H(b"\x01" + r + p)
        fn >>= 1; sn >>= 1
    return sn == 0 and r == root

proofs = json.load(open(os.path.join(here, "timestamp", "inclusion_proofs.json"), encoding="utf-8"))
roots_txt = open(os.path.join(here, "timestamp", "UCAE-SEAL-0017_ROOTS.txt"), encoding="utf-8").read()
root_hex = [l for l in roots_txt.splitlines() if l.startswith("record root")][0].split()[-1]
if root_hex != proofs["record_root"]:
    print("FAIL: record root in inclusion_proofs.json differs from the timestamped ROOTS file"); sys.exit(1)
root = bytes.fromhex(root_hex); bad = 0
for e in proofs["proofs"]:
    f = os.path.join(here, e["public_file"])
    digest = hashlib.sha256(open(f, "rb").read()).hexdigest() if os.path.isfile(f) else None
    leaf = H(b"\x00" + H(b"\x00" + e["sealed_path"].encode() + b"\x00" + bytes.fromhex(e["sha256"])))
    ok = digest == e["sha256"] and verify(e["leaf_index"], e["tree_size"], leaf, [bytes.fromhex(x) for x in e["audit_path"]], root)
    if not ok:
        bad += 1; print("FAIL:", e["public_file"])
print(f"files checked: {len(proofs['proofs'])}  failed: {bad}  record root: {root_hex}")
print("INCLUSION_STATUS", "PASS" if bad == 0 else "FAIL")
sys.exit(0 if bad == 0 else 1)
