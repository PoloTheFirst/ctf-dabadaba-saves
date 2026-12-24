<p align="center"><img src="../../assets/ctf-dabadaba-saves.svg" width="44" height="44" alt="Atelier Saves archive disk"></p>

<h1 align="center">Index validation</h1>

<p align="center"><a href="../../README.md">CTF Dabadaba Saves</a> · <a href="../README.md">Guides</a> · <a href="README.md">Maintainers</a> · <a href="../STATUS.md">Release guide</a></p>

Run the commands in [the maintainer workflow](WORKFLOW.md), then run `python3 -m unittest discover -s tests -v`. The checks use the public index and synthetic data. They need no account, competition files or downloads.

The version in `version.txt` identifies index maintenance work. A contest branch and its original files retain their own history. A candidate becomes a published release only when the maintainer publishes the matching tag and notes.

## Tool licences

The archive’s [licensing notice](../../NOTICE) covers its own work. The supplied Atelier documentation utilities are separate third-party code. The files `tools/version_code.py` and `tools/docs/*.py` carry their original GPL-3.0-or-later notices. See [the accompanying licence](../../tools/docs/COPYING). The archive-specific tests use [LICENSE-CODE](../../LICENSE-CODE).
