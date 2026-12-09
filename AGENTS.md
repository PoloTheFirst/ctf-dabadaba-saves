# Atelier Cockpit status

This repository holds archived CTF material and write-ups published by CTF Archive Bot, one branch per competition. At a milestone or handoff, run `atelierctl project sync --repo "$PWD" --status 'Short verified status'`. If the CLI is unavailable, commit one factual line in `docs/ATELIER_STATUS.md`. Keep credentials out of status text, and never commit a plaintext flag or a presigned URL.

## Verify

Every change keeps three things true: `LICENSE` is CC0 1.0 and covers only the index, manifests, layout and README; `LICENSE-CODE` is MIT and covers scripts; `NOTICE` still names the third-party boundary and the removal policy. Run `atelierctl governance audit --repo .` and expect exit 0 before a commit lands.

## Atelier Cockpit project status

At creation, a milestone or a handoff, run `atelierctl project sync --repo "$PWD" --status 'Short verified status'`. If the CLI is unavailable, commit one verified line in `docs/ATELIER_STATUS.md`.