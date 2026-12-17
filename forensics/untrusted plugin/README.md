# untrusted plugin

| Field | Value |
| :--- | :--- |
| **Challenge Name** | untrusted plugin |
| **Category** | forensics |
| **Point Value** | 454 |
| **Challenge Type** | dynamic |
| **Solved Status** | Unsolved |

## Description

> A customer site rollout on **sites-node-07** left a maintenance job that matches no approved change ticket. The dashboard kept its completion state, but not the site it ran for.  
> The provider runs customer PHP sites in containers, customers manage their own plugins, and some maintenance jobs load a site's enabled plugins.  
> All that was preserved is a raw ext4 image of the node's `/var`. Find the request and the site, and establish where that PHP code actually ran.  
>  
> Start with `IR-BRIEF.md`.  
> Flag format: `shellmates{<action>_<request-uuid>_<site-uuid>_<execution-uuid>}`  
>  
> The Sleuth Kit, `journalctl`, `jq`, `gzip` and coreutils are enough.

**Author:** tarek-ait

## Tags

`forensics`, `disk`, `docker`, `linux`

## Attachments

| Original Filename | Saved File | Storage | Bytes | SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| `untrusted-plugin.zip` | [`untrusted-plugin.zip`](untrusted-plugin.zip) | Kept as-is | 2584656 | `601fa4a02e765976cc73a063ac6407af65e9256ce313dd4a89ae5c524f1d0cf9` |
