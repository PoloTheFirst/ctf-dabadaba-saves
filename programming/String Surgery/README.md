# String Surgery

| Field | Value |
| :--- | :--- |
| **Challenge Name** | String Surgery |
| **Category** | programming |
| **Point Value** | 300 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

You are given a mutable sequence of integers. Process a stream of range operations and answer the requested queries.

All positions are **1-indexed**, and range endpoints are inclusive.

### Input

The first line contains `n q`.

The second line contains `n` integers, the initial sequence.

The next `q` lines contain one operation each:

- `R l r`: Reverse the subarray from `l` through `r`.
- `C l r k`: Rotate the subarray from `l` through `r` to the right by `k` positions. `k` may be larger than the subarray length.
- `M l r p`: Remove the subarray from `l` through `r`, then insert it before position `p` in the shortened sequence. After removal, valid `p` is from `1` through the shortened sequence length plus one.
- `S l r`: Print the sum of the subarray from `l` through `r`.
- `G i`: Print the value at position `i`.

### Output

Print one line for each `S` or `G` operation, in order.

Mutation operations (`R`, `C`, `M`) produce no output.

### Constraints

- `1 <= n <= 200000`
- `1 <= q <= 200000`
- `-1000000000 <= a[i] <= 1000000000`
- `0 <= k <= 1000000000000000000`
- All operation indices are valid.

### Sample Input

```text
5 6
1 2 3 4 5
S 1 5
R 2 4
G 2
C 1 5 2
S 2 4
G 1
```

### Sample Output

```text
15
4
10
2
```
