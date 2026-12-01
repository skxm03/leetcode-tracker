# Runtime: 220 ms
# Memory: 12.5 MB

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