# Runtime: 1 ms
# Memory: 12.3 MB

class Solution:
    def floodFill(self, image, sr, sc, color):
        from collections import deque

        original = image[sr][sc]

        if original == color:
            return image

        rows, cols = len(image), len(image[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        q = deque([(sr, sc)])
        image[sr][sc] = color

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if image[nr][nc] == original:
                        image[nr][nc] = color
                        q.append((nr, nc))

        return image