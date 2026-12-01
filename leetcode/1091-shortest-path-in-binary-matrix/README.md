# 1091. Shortest Path in Binary Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 220 ms |
| Memory | 12.5 MB |
| Submission Date | 2026-12-01T18:54:57.034Z |
| Platform | leetcode |

## Problem Statement

<p>Given an <code>n x n</code> binary matrix <code>grid</code>, return <em>the length of the shortest <strong>clear path</strong> in the matrix</em>. If there is no clear path, return <code>-1</code>.</p>

<p>A <strong>clear path</strong> in a binary matrix is a path from the <strong>top-left</strong> cell (i.e., <code>(0, 0)</code>) to the <strong>bottom-right</strong> cell (i.e., <code>(n - 1, n - 1)</code>) such that:</p>

<ul>
	<li>All the visited cells of the path are <code>0</code>.</li>
	<li>All the adjacent cells of the path are <strong>8-directionally</strong> connected (i.e., they are different and they share an edge or a corner).</li>
</ul>

<p>The <strong>length of a clear path</strong> is the number of visited cells of this path.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: grid = [[0,1],[1,0]]
Output: 2
```

**Example 2:**

```
Input: grid = [[0,0,0],[1,1,0],[1,1,0]]
Output: 4
```

**Example 3:**

```
Input: grid = [[1,0,0],[1,1,0],[1,1,0]]
Output: -1
```

## Constraints

- <code>n == grid.length</code>
- <code>n == grid[i].length</code>
- <code>1 &lt;= n &lt;= 100</code>
- <code>grid[i][j] is 0 or 1</code>

## Solution

```py
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)

        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        dist = [[-1] * n for _ in range(n)]

        q = deque([(0, 0)])
        dist[0][0] = 1

        while q:
            r, c = q.popleft()

            if r == n-1 and c == n-1:
                return dist[r][c]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < n and 0 <= nc < n:
                    if grid[nr][nc] == 0 and dist[nr][nc] == -1:
                        dist[nr][nc] = dist[r][c] + 1
                        q.append((nr, nc))

        return -1
```

[View on LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)
