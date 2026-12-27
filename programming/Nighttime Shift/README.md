# Nighttime Shift 

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Nighttime Shift |
| **Category** | programming |
| **Point Value** | 500 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

A data center must schedule maintenance jobs into discrete time slots. Each slot has a limited capacity.

Every job must either be assigned to one valid slot or skipped with a penalty.

Your goal is to minimize the total penalty. If multiple schedules have the same minimum penalty, choose one that schedules the **largest number of jobs**.

### Input

The first line contains `n T`, the number of jobs and the number of time slots.

The second line contains `T` non-negative integers. The t-th integer is the capacity of time slot `t`.

The next `n` lines each contain five integers:

`release deadline preferred move_cost skip_cost`

For each job, choose exactly one of these options:

1. Assign it to one integer time slot `t` satisfying `release <= t <= deadline`. The slot must have remaining capacity. The assignment penalty is `abs(t - preferred) * move_cost`.
2. Skip the job. The penalty is `skip_cost`.

A job can be assigned at most once. A slot can receive no more jobs than its capacity.

### Output

Print two integers:

`minimum_total_penalty maximum_scheduled_jobs_among_minimum_penalty_schedules`

The second value is the number of jobs assigned to slots, not the number skipped.

### Constraints

- `1 <= n <= 500`
- `1 <= T <= 200`
- `0 <= capacity[t] <= n`
- `1 <= release <= deadline <= T`
- `1 <= preferred <= T`
- `0 <= move_cost, skip_cost <= 100000`

### Sample Input

```text
3 3
1 1 1
1 2 1 2 10
1 3 2 1 10
2 3 3 2 4
```

### Sample Output

```text
0 3
```
