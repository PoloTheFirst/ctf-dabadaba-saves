<p align="center"><img src="assets/ctf-dabadaba-saves.svg" width="92" height="92" alt="Atelier Saves archive disk"></p>

<h1 align="center">CTF Dabadaba Saves</h1>

<p align="center"><strong>Find an event, its handouts and the write-ups that go with them.</strong></p>

<p align="center">
  <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/badges/version.svg"><source media="(prefers-color-scheme: light)" srcset="docs/badges/version.svg"><img src="https://img.shields.io/badge/index-1.0.0-563545?style=flat&amp;labelColor=80435c" alt="Index 1.0.0"></picture></a>
  <a href="#overview"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/badges/feature.svg"><source media="(prefers-color-scheme: light)" srcset="docs/badges/feature.svg"><img src="https://img.shields.io/badge/One_branch_per_event-fcdde6?style=flat&amp;labelColor=80435c" alt="One branch per event"></picture></a>
  <a href="#explore"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/badges/platform.svg"><source media="(prefers-color-scheme: light)" srcset="docs/badges/platform.svg"><img src="https://img.shields.io/badge/Markdown_%2B_JSON-fff1dc?style=flat&amp;labelColor=80435c" alt="Markdown + JSON"></picture></a>
</p>

<p align="center"><a href="https://github.com/PoloTheFirst/ctf-dabadaba-saves/releases/tag/handouts-6-bsides-algiers"><strong>Handouts</strong></a> · <a href="#explore">Explore</a> · <a href="docs/README.md">Guides</a></p>

## Overview

<table>

<tr>
<td width="50%" valign="middle">

### Browse a competition

Start with the branch named after the event. The index lists categories and the challenges in each one.

[Event branches →](https://github.com/PoloTheFirst/ctf-dabadaba-saves/branches)

</td>
<td width="50%" align="center" valign="middle">

**4-bi0sCTF**

`dfir` → `Fl_t` → prompt and attachments

</td>
</tr>

<tr>
<td width="50%" valign="middle">

### Check a handout

Small files sit beside the prompt. Larger attachments have a release link recorded in the index.

[Handout releases →](https://github.com/PoloTheFirst/ctf-dabadaba-saves/releases)

</td>
<td width="50%" align="center" valign="middle">

**index.json**

Name · Size · Checksum · Link

</td>
</tr>
</table>

## Explore

1. Choose the event branch and open `index.json`.
2. Follow the category and challenge name to the prompt.
3. Compare file size and checksum with the index before using a handout.

If a large file is missing from the folder, use its release link in the event index.

## Documentation

[Notice](NOTICE) · [Documentation](docs/README.md) · [Release guide](docs/STATUS.md) · [Release notes](CHANGELOG.md)

Index version **1.0.0** covers the catalog and its checks. Each event keeps its own `index.json` and `handouts-<competition>` release. To reproduce a download, record the competition branch, the commit, the release tag and asset name.

## How it is organised

One **branch per competition**; `main` describes the archive itself. Inside a competition
branch:

| Path | Contents |
| --- | --- |
| `index.json` | the machine-readable index of the competition: categories, challenges, file counts, sizes, checksums and links to the large attachments |
| `<category>/<challenge>/README.md` | the challenge prompt, exactly as the event published it, plus an appendix listing any large attachment |
| `<category>/<challenge>/` | the handouts that fit in git, beside the prompt |
| `writeups/writeup-<id>/` | a write-up body as Markdown plus its manifest |
| `flags.json` | a keyed digest proving a solve was submitted; never a plaintext flag |
| `assets/` | The [Atelier icon](assets/ctf-dabadaba-saves.svg) and original archive artwork |

A competition branch is named after the event, for example `4-bi0sCTF`, and one challenge
inside it reads `4-bi0sCTF/dfir/Fl_t/`.

## How to download

There are three paths, and which one you want depends on the size of what you are after.

**1. Browse.** Open a competition branch, then a category, then a challenge. The prompt is
rendered for you, and the handouts sit in the same folder: open a file, then use *Download*
on the file view. Nothing to install.

**2. Clone the text.** Every file stored in git can be cloned as usual:

```
git clone --branch 4-bi0sCTF --depth 1 https://github.com/PoloTheFirst/ctf-dabadaba-saves.git
```

**3. Large attachments live in Releases.** GitHub blocks a file above 100 MiB inside a git
repository, so a heavy handout — a disk image, a big archive — is attached to a release
instead. Open the **Releases** tab, choose the release named after the competition
(`handouts-<competition>`), and download the file you need. Those files are kept permanently,
download with a normal browser download (resumable), and need no account. The same link is
written in the appendix of the challenge `README.md` and in `index.json`, with its size and
checksum.

### Verify what you downloaded

```
sha256sum FILE
```

Compare the result with the `sha256` recorded for that file in the challenge appendix or in
`index.json`. If they differ, the download was truncated — fetch it again from the release.

## Licensing, and what this archive does not own

* The index, the manifests, the directory layout and this README are released under **CC0 1.0**
  (`LICENSE`), so anyone may reuse them.
* Any script in this repository is **MIT** (`LICENSE-CODE`).
* Mirrored challenge material — prompts, handouts, attachments — belongs to the CTF organisers
  and stays under their terms. It is included verbatim so the event can still be studied after
  the original site goes away. The only addition to a mirrored file is the delimited
  large-attachment appendix described above.
* A write-up remains the copyright of the player who wrote it and is published here with their
  permission.
* The original `assets/logo-100.webp` and `assets/logo-512.png` are third-party game art.
  This project does not license those two files.

See `NOTICE` for the boundary and for the removal policy.

## Removal

An organiser or an author may ask for a challenge or a write-up to be withdrawn. Open an issue
or contact the owner, and the material is removed from the branch and from later releases.
