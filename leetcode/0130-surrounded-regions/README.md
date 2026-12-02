# 130. Surrounded Regions

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Union--Find-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 8 ms |
| Memory | 15.9 MB |
| Submission Date | 2026-12-02T10:48:13.333Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an <code>m x n</code> matrix <code>board</code> containing <strong>letters</strong> <code>&#39;X&#39;</code> and <code>&#39;O&#39;</code>, <strong>capture regions</strong> that are <strong>surrounded</strong>:</p>

<ul>
	<li><strong>Connect</strong>: A cell is connected to adjacent cells horizontally or vertically.</li>
	<li><strong>Region</strong>: To form a region <strong>connect every</strong> <code>&#39;O&#39;</code> cell.</li>
	<li><strong>Surround</strong>: A region is surrounded if none of the <code>&#39;O&#39;</code> cells in that region are on the edge of the board. Such regions are <strong>completely enclosed </strong>by <code>&#39;X&#39;</code> cells.</li>
</ul>

<p>To capture a <strong>surrounded region</strong>, replace all <code>&#39;O&#39;</code>s with <code>&#39;X&#39;</code>s <strong>in-place</strong> within the original board. You do not need to return anything.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]

Output: [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

Explanation:

In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.
```

**Example 2:**

```
Input: board = [["X"]]

Output: [["X"]]
```

## Constraints

- <code>m == board.length</code>
- <code>n == board[i].length</code>
- <code>1 &lt;= m, n &lt;= 200</code>
- <code>board[i][j]</code> is <code>&#39;X&#39;</code> or <code>&#39;O&#39;</code>.

## Solution

```py
from collections import deque

class Solution:
    def solve(self, board):
        if not board or not board[0]:
            return

        n, m = len(board), len(board[0])
        q = deque()

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def add(r, c):
            if board[r][c] == 'O':
                board[r][c] = '#'
                q.append((r, c))

        for r in range(n):
            add(r, 0)
            add(r, m - 1)

        for c in range(m):
            add(0, c)
            add(n - 1, c)

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < n and 0 <= nc < m:
                    add(nr, nc)

        for r in range(n):
            for c in range(m):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == '#':
                    board[r][c] = 'O'
```

[View on LeetCode](https://leetcode.com/problems/surrounded-regions/)
