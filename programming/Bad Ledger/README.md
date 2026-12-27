# Bad Ledger

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Bad Ledger |
| **Category** | programming |
| **Point Value** | 100 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

**Veyron Industrial Systems** has recovered a damaged accounting export. Some records are malformed, some have invalid checksums, and some transaction IDs appear more than once.

Reconstruct the account balances using only accepted records.

### Input

The first line contains an integer `N`, the number of records. The next `N` lines each contain one record in this format:

`ID|ACCOUNT|AMOUNT|CHECK`

A record is valid only when all of the following rules hold:

- `ID` matches `[A-Z0-9]{1,12}`.
- `ACCOUNT` matches `[a-z][a-z0-9_]{0,15}`.
- `AMOUNT` is a canonical signed decimal integer. A leading `+` is forbidden, and leading zeroes are forbidden except for `0`.
- `AMOUNT` is between `-1000000` and `1000000`, inclusive.
- `CHECK` is a canonical non-negative decimal integer.
- `CHECK` equals the sum of ASCII byte values in `ID:ACCOUNT:AMOUNT`, modulo `997`.

Malformed records are ignored. An ID becomes used only when its record is accepted. Ignore any later valid record using the same accepted ID.

### Output

For every account with at least one accepted transaction, print:

`ACCOUNT BALANCE`

Print accounts in ascending lexicographical order. Balances are integer cents. Print accounts even if their final balance is zero.

If no records are accepted, print nothing.

### Constraints

- `1 <= N <= 100000`
- Each record line is at most 128 bytes.

### Sample Input

```text
3
TX1|alice|125|2
TX2|bob|-50|791
TX3|alice|75|957
```

### Sample Output

```text
alice 200
bob -50
```
