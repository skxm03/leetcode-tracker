# Runtime: 5 ms
# Memory: 12.3 MB

from collections import deque

class Solution:
    def orangesRotting(self, grid):
        n, m = len(grid), len(grid[0])

        q = deque()
        dist = [[-1] * m for _ in range(n)]

        fresh = 0

        # Initialise all rotten oranges as BFS sources
        for r in range(n):
            for c in range(m):
                if grid[r][c] == 2:
                    q.append((r, c))
                    dist[r][c] = 0
                elif grid[r][c] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < n and 0 <= nc < m:
                    if grid[nr][nc] == 1 and dist[nr][nc] == -1:
                        dist[nr][nc] = dist[r][c] + 1
                        q.append((nr, nc))

        ans = 0

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 1:
                    if dist[r][c] == -1:
                        return -1

                    ans = max(ans, dist[r][c])

        return ans