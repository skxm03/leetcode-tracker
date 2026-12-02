# Runtime: 100 ms
# Memory: 13.2 MB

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