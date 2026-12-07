# CNS UCAE — Public Evidence of the Kernel Trial of 17 November 2026

**Anthony Moreno** · Causal Nexus Systems LLC · Orlando, Florida, USA
**Patent pending** — U.S. Provisional Patent Applications **64/183,470** and **64/213,817**
**Preprint** — Moreno, A. (2026). *Exact Temporal Adversarial Radii for Secure State Estimation with Interval Evidence* (v2). Zenodo. [doi:10.5281/zenodo.24950773](https://doi.org/10.5281/zenodo.24950773) (v1: [doi:10.5281/zenodo.24377673](https://doi.org/10.5281/zenodo.24377673))

UCAE is a deterministic admission kernel: before an action that depends on sensor evidence is taken, it certifies how many independent sensor families an adversary would have to corrupt for the decision to be wrong. The preprint gives the mathematics and the proofs. This repository publishes the **evidence of the official trial** of the kernel whose code those proofs cover, so that anyone can check, without trusting us and without the source code, that the results are intact, reproducible and dated.

## What you can verify yourself

| # | Check | How | What it shows |
|---|---|---|---|
| 1 | Every file of each run package has its recorded SHA-256, and the package Merkle root recomputes | `bash runs/<run>/verify_package.sh` | The run reports were not altered |
| 2 | The run with network access and the run with every network service disabled have the same **results seal** | `seal/run_seal.txt` of both runs | Results do not depend on the network or on the moment of execution |
| 3 | Every file here is a leaf of the record sealed on 17 November 2026 | `python3 tools/verify_inclusion.py` | These exact files existed when the record was sealed |
| 4 | That record's root is timestamped in the Bitcoin blockchain | `ots verify timestamp/UCAE-SEAL-0017_ROOTS.txt.ots` | The date cannot be back-filled |
| 5 | The release files match their checksums | `RELEASE_SHA256SUMS.txt` | Nothing was added or changed in this release |

Run everything at once with `bash tools/verify_all.sh` (Python 3 standard library; the OpenTimestamps client is optional). Details in [VERIFY.md](VERIFY.md).

## Results at a glance

Two runs of the same trial on 17 November 2026, one online and one offline, **ALL PASS** in 12 of 12 phases each, with the same results seal `fd0d1d5deff3920317245ea08b871066bd56b76dfc486527bb34369ac0bf37ee`. The phases cover source and environment integrity, build and tests, 30 sealed falsifiable evidence phases (each claim must hold and each planted corruption must be detected), an independent cross-language reference, requirements traceability and machine-checked theorems, C ABI conformance, determinism, acceptance on an Arm Cortex-M7 (emulated and on silicon), real flight data (public ALFA dataset, aggregates only) and an attack campaign on the silicon.

**Silicon attack campaign (NXP i.MX RT1062, Arm Cortex-M7 at a measured 600 MHz).** The campaign was pre-registered and committed on 2026-11-17 at 21:12:50 UTC, when the Bitcoin chain tip was block 976,321, together with the hashes of the sealed kernel image, the tools and the expected counts. Every attack instance was derived from the hash of block 976,327 (`0000000000000000000017db07c135f02ee2ee0c4d0de29c472b0680b736a356`), mined at 21:54:41 UTC, so the attacks could not be chosen after seeing the system. Every section digest on the silicon equalled the 64-bit x86 reference.

| Section | Result |
|---|---|
| A. Evidence, authority and behaviour (15,000 evidence instances, 600 temporal windows, 150 formation decisions, 192 authenticated attacks) | 0 on every criterion: no certified radius above the brute-force radius, no wrong claim admitted within the fault budget, temporal soundness, never admitted with too few voters, grouping never raises a radius, no authority, signature or replay attack admitted |
| A2, wrong claims admitted beyond the fault budget | 291 of 2,484. **This is expected, not a failure:** when more families lie than the declared budget, the certificate says so by definition; the count is reported so that the budget's meaning is visible |
| A3, proven lies | 100% of attacked windows |
| A5, declared independence over-states the adversary cost | 72 of 150 decisions — the reason fault groups are measured rather than declared |
| A8, tailoring to hidden probes | 2,291 evasions in 20,000 trials (11.46%) vs 11.54% predicted |
| B. Computational denial | 0 unsound admission bounds in 200 exact cases; worst frame 248,828 cycles of a 2,400,000-cycle budget |
| C. Malformed inputs | 200,000 hostile frames, policies and bus words: no panic or hard fault, every outcome identical to x86-64 |
| D. Single-bit faults in memory | 0 of 1,000 undetected in each of evidence, certificate and policy (without the checks, an evidence flip changed the decision 660 times) |
| E. Endurance | 900 s, 2,326,080 frames, 0 deviations; worst frame 249,580 cycles (observed, not a proven worst case) |
| Real windows | 128 ALFA windows certified on the silicon, identical to x86-64 |

## What is not here

No source code, binaries, Lean proofs, keys, internal parameters, raw data or local paths. This package lets you verify **integrity, determinism and dating** of the results; it does not let you re-execute the kernel. Independent review of the code and proofs is possible under a non-disclosure agreement.

## About the header lines inside `runs/`

The files under `runs/` are **byte-identical** to the internal record sealed on 17 November 2026. Their header lines still read "CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470 — DO NOT PUBLISH" and use internal release names (for example "M5.9.2", "crate cns-ucae 0.5.92"). Those lines were written before the author decided to publish this package; changing them would break the hashes that make it verifiable. The author released these files on 7 December 2026. The applications that now cover the methods are U.S. 64/183,470 and 64/213,817. See [NOTICE.md](NOTICE.md).

## Layout

```
runs/online_UCAE_TRIAL_20261117T215801Z/    run with network access (unmodified)
runs/offline_UCAE_TRIAL_20261117T222805Z/   run with every network service disabled (unmodified)
timestamp/UCAE-SEAL-0017_ROOTS.txt(.ots)    sealed record roots and their Bitcoin timestamp
timestamp/inclusion_proofs.json             RFC 9162 inclusion proof of every file in runs/
tools/verify_inclusion.py, tools/verify_all.sh
VERIFY.md  NOTICE.md  LICENSE.txt  CITATION.cff  RELEASE_SHA256SUMS.txt
```

## How to cite

Moreno, A. (2026). *Exact Temporal Adversarial Radii for Secure State Estimation with Interval Evidence: Peak, Persistent and Total Corruption Budgets, Coupled Dynamics, and Certified Dynamics Trust* (Version v2). Zenodo. https://doi.org/10.5281/zenodo.24950773

Causal Nexus Systems LLC · https://www.causalnexussystems.com
