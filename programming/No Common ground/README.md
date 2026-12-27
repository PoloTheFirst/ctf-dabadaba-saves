# No Common ground

| Field | Value |
| :--- | :--- |
| **Challenge Name** | No Common ground |
| **Category** | programming |
| **Point Value** | 800 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

## 1. Initial State

The database begins with:

- One branch named `main`.
- One immutable version numbered `0`.
- An empty key-value mapping.
- `main` pointing to version `0`.
- `main` selected as the current branch.

Keys and values are signed integers.

Keys are unique within a version. A stored value of `0` is not equivalent to an absent key.

Every successful `SET`, `DEL`, `MERGE`, or `PICK` creates a new immutable version, even if the resulting mapping is identical to its parent.

New version IDs are assigned sequentially, starting at `1`. Failed merges and failed picks do not consume version IDs.

All previous versions remain accessible.

## 2. Input

The first line contains an integer `Q`, the number of commands.

The next `Q` lines each contain one command.

### Mutation commands

`SET key value`

Store `value` under `key` in the current branch. Create a new version with the previous HEAD as its sole parent.

Print the new version ID.

`DEL key`

Remove `key` if it exists. Create a new version even if the key was absent.

Print the new version ID.

### Branch commands

`FORK name`

Create a new branch named `name`, pointing to the current HEAD. The current branch does not change.

Print `OK`.

`SWITCH name`

Select an existing branch as the current branch.

Print `OK`.

`HEAD`

Print the version ID pointed to by the current branch.

### Query commands

`GET key`

Print the stored value or `NULL` if the key is absent.

`SUM l r`

Print the sum of values whose keys fall in the inclusive interval `[l, r]`. The sum of an empty range is `0`.

`KTH k`

Find the k-th smallest stored key in the current version, using 1-based indexing.

Print `key value`, or `NULL` if fewer than `k` keys exist.

`RANK key`

Print the number of stored keys strictly smaller than `key`.

### Historical queries

Historical queries operate on an immutable version rather than the current branch.

- `HGET version key`
- `HSUM version l r`
- `HKTH version k`
- `HRANK version key`

They have the same output rules as their non-historical counterparts.

Historical queries do not create versions or modify branches.

### Difference queries

`DIFF name`

Compare the current branch's state against the state pointed to by branch `name`.

Print the number of keys whose stored values differ.

An absent key and a key storing zero are different.

## 3. Three-Way Merging

`MERGE name`

Merge the current branch with branch `name`.

Every version has one or two parent links:

- `SET`, `DEL`, and `PICK` versions have one parent.
- Successful `MERGE` versions have two parents: the current branch's previous HEAD first, and the source branch's HEAD second.
- Version `0` has no parents.

A version is considered an ancestor of itself.

Find all common ancestors of the current HEAD and the source branch's HEAD.

The **merge base** is the common ancestor with the greatest numerical version ID.

Let:

- `B` = mapping stored by the merge-base version.
- `O` = current branch's mapping.
- `T` = source branch's mapping.

For every key appearing in at least one of these mappings, compare its values. Treat an absent key as a separate special value.

Apply the following rules in order:

1. If `O == T`, keep that value.
2. Otherwise, if `O == B`, take `T`.
3. Otherwise, if `T == B`, keep `O`.
4. Otherwise, mark the key as conflicting.

If at least one conflict exists, print:

`CONFLICT count smallest_key`

Where `count` is the number of conflicting keys and `smallest_key` is the numerically smallest conflicting key.

A failed merge must not change any branch, mapping, or version ID.

If there are no conflicts, create a new version with the merged mapping and two parent links. Update only the current branch's HEAD.

Print:

`MERGED version_id`

A successful merge creates a new version even if the merged mapping is unchanged.

## 4. Cherry-Picking

`PICK version`

The selected version must have been created by `SET` or `DEL`.

Let:

- `B` = mapping of the selected version's parent.
- `T` = mapping of the selected version.
- `O` = mapping of the current branch.

Apply the same three-way rules defined for merging, using `B`, `O`, and `T`.

Since the selected commit is a single `SET` or `DEL`, it can change at most one key.

If a conflict occurs, print:

`CONFLICT 1 key`

Do not change the current branch.

Otherwise, create a new version with the resulting mapping and the current HEAD as its sole parent.

Print:

`PICKED version_id`

A successful pick always creates a version, even if no values change.

## 5. Output

Print exactly one line for each input command, using the rules above.

No debugging information, prompts, or additional text may be written to stdout.

## 6. Constraints

- `1 <= Q <= 100000`
- `-1000000000 <= key <= 1000000000`
- `-1000000000 <= value <= 1000000000`
- At most 50,000 distinct keys.
- At most 1,000 branches.
- At most 2,000 combined `MERGE` and `DIFF` commands.
- Branch names match `[a-zA-Z][a-zA-Z0-9_]{0,15}`.
- Branch names are case-sensitive.
- All branch creation names are unused.
- All branch references exist.
- All historical version IDs exist when referenced.
- `PICK` references only versions created by `SET` or `DEL`.
- Every `SUM` or `HSUM` satisfies `l <= r`.
- Every `KTH` or `HKTH` has `k >= 1`.

All sum calculations fit in a signed 64-bit integer.

## 7. Sample Input

```text
12
HEAD
SET 5 10
FORK dev
SET 5 20
SWITCH dev
SET 7 3
MERGE main
SUM 1 10
KTH 2
HGET 1 5
DIFF main
HEAD
```

## Sample Output

```text
0
1
OK
2
OK
3
MERGED 4
23
7 3
10
1
4
```

## 8. Your Objective

Implement all commands and reproduce the exact output for every valid input.

A correct solution must preserve old versions without destroying historical state, handle arbitrary branching histories, resolve conflicts correctly, and process large workloads efficiently.

**History is immutable. Your mistakes aren't.**
