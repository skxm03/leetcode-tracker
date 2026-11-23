# Runtime: 0 ms
# Memory: 12 MB

class Solution(object):
    def rob(self, nums):
        n = len(nums)
        dp = [-1]*n
        def solve(i):
            if i >= n:
                return 0
            if dp[i] != -1:
                return dp[i]
            
            dp[i] = max(nums[i] + solve(i+2), solve(i+1))
            return dp[i]
        return solve(0)
        
        