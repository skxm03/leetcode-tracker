# Runtime: 5498 ms
# Memory: 91.2 MB

class Solution(object):
    def findLength(self, nums1, nums2):
        n, m = len(nums1), len(nums2)

        dp = [[-1]*m for _ in range(n)]

        def solve(i, j):
            if i == n or j == m:
                return 0

            if dp[i][j] != -1:
                return dp[i][j]

            if nums1[i] == nums2[j]:
                dp[i][j] = 1 + solve(i+1, j+1)
                return dp[i][j]
            
            dp[i][j] = 0
            return dp[i][j]

        ans = 0
        for i in range(n):
            for j in range(m):
                ans = max(ans, solve(i, j))
        return ans

        

        