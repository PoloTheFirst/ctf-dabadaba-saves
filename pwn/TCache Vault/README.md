# TCache Vault

| Field | Value |
| :--- | :--- |
| **Challenge Name** | TCache Vault |
| **Category** | pwn |
| **Point Value** | 500 |
| **Challenge Type** | application_target |
| **Solved Status** | Unsolved |

## Description

The API claims fixed-size records, seals a record, releases records, writes a length-bounded payload, and inspects at most 16 bytes of a live unsealed record. A released record permits only an 8-byte metadata view. One write operation has a single-byte boundary defect. Addresses and allocator diagnostics are suppressed.
