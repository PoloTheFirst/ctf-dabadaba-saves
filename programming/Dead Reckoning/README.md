# Dead Reckoning

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Dead Reckoning |
| **Category** | programming |
| **Point Value** | 200 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

A courier network contains weighted, two-way roads. You have one express pass that can be used on **at most one road**. When used, that road costs `floor(weight / 2)` instead of its normal weight.

Find the cheapest route from the start node to the destination.

### Input

The first line contains four integers:

`n m s t`

- `n`: Number of nodes, numbered 1 through n.
- `m`: Number of undirected roads.
- `s`: Starting node.
- `t`: Destination node.

The next `m` lines each contain:

`u v w`

This describes an undirected road between `u` and `v` with positive weight `w`.

You may use the express pass zero or one times, on any single road in your route.

### Output

Print one integer: the minimum possible route cost.

Print `-1` if the destination is unreachable.

### Constraints

- `1 <= n <= 100000`
- `0 <= m <= 200000`
- `1 <= w <= 1000000000`

### Sample Input

```text
5 6 1 5
1 2 10
2 5 10
1 3 2
3 4 2
4 5 20
2 3 3
```

### Sample Output

```text
10
```
