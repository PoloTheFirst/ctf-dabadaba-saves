# Grand Theft Auto VIIX

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Grand Theft Auto VIIX |
| **Category** | forensics |
| **Point Value** | 465 |
| **Challenge Type** | dynamic |
| **Solved Status** | Unsolved |

## Description

Our V2X misbehaviour detection system flagged unusual lamp behaviour from one
of the vehicles on the network. We suspect that vehicle is compromised and is
leaking data off the fleet.

We dumped the memory of its V2X client process, together with the process log,
for investigation.

Find what is being leaked.

The dump is from a 64-bit Linux x86-64 process. The executable is not
included and neither are its symbols. The vehicle was not alone on the
network and other stations were transmitting.

**Author:** Rxxxf

## Attachments

| Original Filename | Saved File | Storage | Bytes | SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| `v2x-client.core` | [`Grand Theft Auto VIIX.tar.gz`](Grand%20Theft%20Auto%20VIIX.tar.gz) | Bundled (.tar.gz) | 905928 | `771d14ee5823cf34e2cf65a8035f21ad1fbbfd6e5d9acd845bb07212fa283e4c` |
| `v2x-client.log` | [`Grand Theft Auto VIIX.tar.gz`](Grand%20Theft%20Auto%20VIIX.tar.gz) | Bundled (.tar.gz) | 905928 | `771d14ee5823cf34e2cf65a8035f21ad1fbbfd6e5d9acd845bb07212fa283e4c` |
