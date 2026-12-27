# Garbage Day

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Garbage Day |
| **Category** | programming |
| **Point Value** | 300 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

You are implementing a tiny deterministic memory allocator. The memory arena contains addresses from `0` through `capacity - 1`. Initially, the entire arena is one free block.

The allocator uses **first fit by increasing address**.

### Input

The first line contains `capacity q`.

Each of the next `q` lines is one operation:

- `A id size alignment`: Allocate `size` bytes with the requested alignment.
- `F id`: Free the allocation with identifier `id`.
- `Q`: Print allocator statistics.

For an allocation, examine free intervals in increasing starting-address order. For a free interval `[start, end)`, compute the smallest address `x >= start` that is divisible by `alignment`.

The allocation fits if `x + size <= end`. Use the first free interval where it fits.

When an allocation succeeds, the alignment gap before it and the unused suffix after it remain free intervals. On failure, print `-1`.

An allocation ID may be active only once. A duplicate active ID fails with `-1`.

For `F id`, print `OK` if the ID is currently allocated, free its interval, and coalesce all adjacent free intervals. If the ID is not active, print `-1`.

For `Q`, print four integers:

`free_bytes largest_free_block free_block_count allocated_blocks`

### Output

Print one line for each operation, in order.

- `A`: Allocated address or `-1`.
- `F`: `OK` or `-1`.
- `Q`: Four allocator statistics.

### Constraints

- `1 <= capacity <= 1000000000`
- `1 <= q <= 10000`
- `1 <= size <= capacity`
- `alignment` is a power of two, between 1 and 1048576.
- IDs contain 1 to 24 non-whitespace characters.

### Sample Input

```text
32 6
A x 8 16
A y 8 16
Q
F x
A z 12 8
Q
```

### Sample Output

```text
0
16
16 8 2 2
OK
0
12 8 2 2
```
