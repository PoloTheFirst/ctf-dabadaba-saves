<p align="center"><img src="../../assets/ctf-dabadaba-saves.svg" width="44" height="44" alt="Atelier Saves archive disk"></p>

<h1 align="center">Keep index verification independent of competition branches</h1>

<p align="center"><a href="../../README.md">CTF Dabadaba Saves</a> · <a href="../README.md">Guides</a> · <a href="../ARCHITECTURE.md">Architecture</a> · <a href="../VERSIONS.md">Versions</a></p>

**Status:** accepted

## Context

Readers can use the public index without retrieving any competition data. Competition owners may request removal of material at a later date.

## Decision

Version the index and its tooling together. Verify the two existing artwork files by digest and use synthetic fixtures for changed or unexpected files. Run these checks on the default branch and on proposed updates to it.

## Consequences

A contributor can verify the index offline. The checks cannot establish whether an external download is still available. After an approved artwork change, review the corresponding entries in `docs/_meta/artwork.json`.
