# Runtime: 8 ms
# Memory: 15.9 MB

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