# Temporary Friends

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Temporary Friends |
| **Category** | programming |
| **Point Value** | 400 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

A social network changes over time. Friendships can be added and removed, and you must answer connectivity queries about the network at the exact moment each query appears.

The graph is undirected. Parallel edges and self-loops are allowed.

### Input

The first line contains `n q`, the number of vertices and operations. Vertices are numbered from `1` through `n`.

Each of the next `q` lines is one of:

- `+ id u v`: Add an undirected edge with identifier `id` between `u` and `v`.
- `- id`: Remove the currently active edge with identifier `id`.
- `? u v`: Print `YES` if `u` and `v` are connected, otherwise `NO`.
- `S u`: Print the size of the connected component containing `u`.
- `C`: Print the current number of connected components.

An edge ID is unique throughout one test case. Every removal refers to an active edge. Every addition uses an ID that has not appeared before.

### Output

Print one line for every query operation (`?`, `S`, or `C`), in the same order.

### Constraints

- `1 <= n <= 200000`
- `1 <= q <= 200000`
- All vertices are valid.

### Sample Input

```text
5 7
C
+ e1 1 2
? 1 2
+ e2 2 3
S 1
- e1
C
```

### Sample Output

```text
5
YES
3
4
```
