# Hash Puzzles 6

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 6 |
| **Category** | hash puzzles |
| **Point Value** | 500 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

The maze has four directions. Unfortunately, the doors keep changing.

Every move changes the hash. Every hash changes the doors.

Find a valid route through the maze that is **exactly 190 moves long**.

### Maze

The maze is a 4×4 grid.

- Start: `(0, 0)` (top-left).
- Destination: `(3, 3)` (bottom-right).
- You may move Up, Down, Left, or Right.
- You cannot leave the grid.
- Reaching the destination immediately ends your route.

### Door rules

At every step, calculate:

`SHA256("idkmaze037:" + path_so_far)`

The input is encoded as ASCII. `path_so_far` begins as an empty string.

Read the first four hexadecimal characters of the resulting digest.

They correspond to doors in this order:

`U D L R`

A door is open when its hexadecimal character is one of:

`b c d e f`

Otherwise, it is closed.

You may only move through an open door.

After moving, append the corresponding uppercase direction letter to your path and recalculate the hash.

### Submission

Submit a string containing exactly 190 characters from `UDLR`.

The submitted route must:

- Contain exactly 190 moves.
- Obey every hash-controlled door.
- Never leave the grid.
- Reach `(3, 3)` on its final move.
- Never reach the destination earlier.

Find your way out.
