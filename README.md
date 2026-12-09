# ctf-dabadaba-saves

Archive of CTF challenge material and write-ups, published by
[CTF Archive Bot](https://github.com/PoloTheFirst/ctf-archive-bot).

## What lives here

| Path | Contents |
| --- | --- |
| `index.json` (per branch) | the machine-readable index of one competition |
| `<category>/<challenge>/` | challenge prompt, handouts and the collected thread transcript |
| `writeups/writeup-<id>/` | a write-up body as Markdown plus its manifest |
| `flags.json` (per challenge) | a keyed digest proving a solve; never the plaintext flag |
| `assets/` | the repository mark |

One git branch per competition keeps each event readable on its own, so `main`
stays the description of the archive and `4-bi0sCTF` holds that event.

## Status

This repository is being prepared. Packages are currently delivered as
expiring presigned links from object storage; publishing the same packages as
GitHub Releases, and writing accepted write-ups here automatically, are
designed but not shipped yet. See `docs/maintainers/DELIVERY_PLAN.md` in the
bot repository for the plan.

## Licensing, and what this archive does not own

* The index, the manifests, the directory layout and this README are released
  under **CC0 1.0** (`LICENSE`), so anyone may reuse them.
* Any script in this repository is **MIT** (`LICENSE-CODE`).
* Mirrored challenge material — prompts, handouts, attachments — belongs to the
  CTF organisers and stays under their terms. It is included verbatim so the
  event can still be studied after the original site goes away.
* A write-up remains the copyright of the player who wrote it and is published
  here with their permission.
* The repository mark in `assets/` is third-party game art used as a project
  mark, not licensed by this project.

See `NOTICE` for the boundary and for the removal policy.

## Removal

An organiser or an author may ask for a challenge or a write-up to be
withdrawn. Open an issue or contact the owner, and the material is removed
from the branch and from later packages.
