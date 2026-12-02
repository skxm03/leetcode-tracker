# 1020. Number of Enclaves

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Union--Find-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 100 ms |
| Memory | 13.2 MB |
| Submission Date | 2026-12-02T10:47:20.034Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an <code>m x n</code> binary matrix <code>grid</code>, where <code>0</code> represents a sea cell and <code>1</code> represents a land cell.</p>

<p>A <strong>move</strong> consists of walking from one land cell to another adjacent (<strong>4-directionally</strong>) land cell or walking off the boundary of the <code>grid</code>.</p>

<p>Return <em>the number of land cells in</em> <code>grid</code> <em>for which we cannot walk off the boundary of the grid in any number of <strong>moves</strong></em>.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: grid = [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]
Output: 3
Explanation: There are three 1s that are enclosed by 0s, and one 1 that is not enclosed because its on the boundary.
```

**Example 2:**

```
Input: grid = [[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]]
Output: 0
Explanation: All 1s are either on the boundary or can reach the boundary.
```

## Constraints

- <code>m == grid.length</code>
- <code>n == grid[i].length</code>
- <code>1 &lt;= m, n &lt;= 500</code>
- <code>grid[i][j]</code> is either <code>0</code> or <code>1</code>.

## Solution

```py
from collections import deque

class Solution:
    def numEnclaves(self, grid):
        n, m = len(grid), len(grid[0])
        q = deque()

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def add(r, c):
            if grid[r][c] == 1:
                grid[r][c] = 0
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

        return sum(cell == 1 for row in grid for cell in row)
```

[View on LeetCode](https://leetcode.com/problems/number-of-enclaves/)
