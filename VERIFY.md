# How to verify this package

Requirements: Python 3 (standard library only). Optional: the OpenTimestamps client (`pip install opentimestamps-client`).

```bash
git clone <this repository> && cd <repository>
bash tools/verify_all.sh
```

1. **Run packages.** `runs/<run>/verify_package.sh` recomputes the SHA-256 of every file listed in `internal_audit/package_files_sha256.csv` and the package Merkle root (SHA-256, interior nodes prefixed 0x01, odd node paired with itself) and compares it with `internal_audit/package_merkle_root.txt`. Expected: `VALIDATION_STATUS PASS` for both runs.
2. **Online = offline.** The `results_seal` line of `seal/run_seal.txt` is identical in both runs (`fd0d1d5d…f37ee`); `runs/offline_*/internal_audit/online_vs_offline_seals.txt` records the comparison made during the trial.
3. **Inclusion in the sealed record.** `tools/verify_inclusion.py` checks, for each file, an RFC 9162 inclusion proof up to the record root of UCAE-SEAL-0017 (460 files, 17 November 2026). Leaf data = SHA-256(0x00 ‖ sealed path ‖ 0x00 ‖ file SHA-256); leaf hash = SHA-256(0x00 ‖ leaf data); node = SHA-256(0x01 ‖ left ‖ right). The sealed paths are the paths of the files in the internal record. Expected: `INCLUSION_STATUS PASS`. Changing a single byte of any file makes it fail.
4. **Bitcoin timestamp.** `ots verify timestamp/UCAE-SEAL-0017_ROOTS.txt.ots` shows the Bitcoin block that attests the existence of `UCAE-SEAL-0017_ROOTS.txt`, whose `record root` line is the root used in step 3.
5. **Release checksums.** `shasum -a 256 -c RELEASE_SHA256SUMS.txt`.

What these checks establish: the reports are unaltered, the results did not depend on the network, and these files existed when the record was sealed. They do not establish that the kernel is correct; that is the subject of the preprint and of independent review.
