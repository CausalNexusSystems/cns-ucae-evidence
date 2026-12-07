# CNS UCAE — Kernel Trial Report
UCAE M5.9.2 · Causal Nexus Systems LLC · Orlando, FL · CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470 — DO NOT PUBLISH

- Trial: UCAE KERNEL TRIAL M5.9.2 (crate cns-ucae 0.5.92: code proved in Lean (Charon + Aeneas; rewrites R1, R3-A, R5-S, R6-bis-I), same results as the sealed predecessor; Cortex-M7 identity 15/15 in QEMU and 6/6 on the i.MX RT1062 silicon at 600 MHz)
- Run: UCAE_TRIAL_20261117T222805Z
- Network: offline — macOS networksetup (Wi-Fi and every enabled network service off)
- Compared with: UCAE_TRIAL_20261117T215801Z
- RESULTS SEAL: fd0d1d5deff3920317245ea08b871066bd56b76dfc486527bb34369ac0bf37ee
- Verdict: **ALL PASS**

| Phase | Name | Verdict |
|---|---|---|
| 0 | Network Status Verification | PASS |
| 1 | Source & Environment Integrity | PASS |
| 2 | Build & Test Suite (offline, vendored) | PASS |
| 3 | Sealed Evidence Run (30 falsifiable phases) | PASS |
| 4 | Independent Cross-Language Reference | PASS |
| 5 | Requirements Traceability & Machine-Checked Theorems | PASS |
| 6 | C ABI Conformance | PASS |
| 7 | Honesty Checks, Kernel Integrity, Module Isolation & Release Identity | PASS |
| 8 | Determinism — Replay, Online/Offline & Cross-Platform | PASS |
| 9 | Acceptance (UCAE M5.9.2 suites; Cortex-M7 in QEMU and on the i.MX RT1062 silicon) | PASS |
| 10 | Real Flight Data (ALFA, CC0; local, aggregates only) | PASS |
| 11 | Silicon Attack Campaign (i.MX RT1062; Bitcoin-seeded) | PASS |

## Sealed evidence phases (kernel)
- baseline-before: ADMITTED
- kat-cross-language: ADMITTED
- differential-20000: ADMITTED
- theorem1-exact-radius: ADMITTED
- certificate-soundness: ADMITTED
- admission-scenarios: ADMITTED
- measured-platform-real-tpm: ADMITTED
- fast-path-tesla: ADMITTED
- bus-adapters: ADMITTED
- traceability: ADMITTED
- joint-radius: ADMITTED
- robust-conformal: ADMITTED
- online-coverage: ADMITTED
- group-faults: ADMITTED
- exact-joint-radius: ADMITTED
- fresh-probes: ADMITTED
- authority-k-of-n: ADMITTED
- bitcoin-beacon-and-fresh-paths: ADMITTED
- temporal-radius: ADMITTED
- coupled-radius: ADMITTED
- dynamics-trust: ADMITTED
- ledger-and-log: ADMITTED
- anytime-valid-audit: ADMITTED
- cortex-m7-identity-and-cost: ADMITTED
- envelope-voting: ADMITTED
- dynamics-trust-vector: ADMITTED
- frame-budget: ADMITTED
- regression-inherited-results: ADMITTED
- rt1062-silicon: ADMITTED
- baseline-after: ADMITTED

## Online vs offline
```
# UCAE M5.9.2 (crate cns-ucae 0.5.92) — CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470
ONLINE vs OFFLINE — UCAE RESULTS SEAL
  RUN 1 online : UCAE_TRIAL_20261117T215801Z  fd0d1d5deff3920317245ea08b871066bd56b76dfc486527bb34369ac0bf37ee
  RUN 2 offline: UCAE_TRIAL_20261117T222805Z  fd0d1d5deff3920317245ea08b871066bd56b76dfc486527bb34369ac0bf37ee
  reference    : REFERENCE_RESULTS_SEAL_UCAE_M5_9_2  fd0d1d5deff3920317245ea08b871066bd56b76dfc486527bb34369ac0bf37ee
  RESULT       : MATCH — same results with and without internet
```

Scope: research software; test vectors are synthetic or recorded. CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470 — DO NOT PUBLISH.
