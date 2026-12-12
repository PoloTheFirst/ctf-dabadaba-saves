# psx-crawler

| Field | Value |
| :--- | :--- |
| **Challenge Name** | psx-crawler |
| **Category** | Reverse Engineering |
| **Point Value** | 421 |
| **Challenge Type** | dynamic |
| **Solved Status** | Unsolved |

## Description

Crawler Is Now On The PlayStation1!!!<br>
When you flip the case the game came in it says: "There was a graveyard where now there is an igloo."<br>

Controls:
<ul>
<li> D-Pad: movement
<li> O: interact
<li> X: attack
<li> Start: menu
</ul>
<br>
Bridge:<br>

> run command
<br>
<code>
$ python3 bridge/bridge.py --link tcp://127.0.0.1:6699 --server HOST:1337
</code>
<br>
Flag Format: <code>nite{flag string found in the game in lowercase}</code>

<p style="color: #ffcc00;">Author: bitfl1p</p>

## Connection Info

```text
ncat --ssl psxcrawler.challsa.nitectf.com 1337
```

## Tags

`Reverse Engineering`

## Attachments

| Original Filename | Saved File | Storage | Bytes | SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| `handout.zip` | [`handout.zip`](handout.zip) | Kept as-is | 413860 | `62bca3d075dc5344f4f7b8163edad749339df33061187fab4cab9d778faf8b62` |
