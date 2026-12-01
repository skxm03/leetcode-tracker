# Runtime: 242 ms
# Memory: 27.8 MB

class Solution(object):
    def numIslands(self, grid):
        n, m = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if r < 0 or r >= n or c < 0 or c >= m:
                return

            if grid[r][c] == "0":
                return

            grid[r][c] = "0"

            for dr, dc in directions:
                dfs(r + dr, c + dc)

        islands = 0

        for r in range(n):
            for c in range(m):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)

        return islands