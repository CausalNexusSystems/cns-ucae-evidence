#!/usr/bin/env bash
# UCAE M5.9.2 (crate cns-ucae 0.5.92) — CONFIDENTIAL, PRE-PATENT — USPTO Provisional Application No. 64/183,470
cd "$(dirname "$0")/internal_audit" && python3 validate_package.py
