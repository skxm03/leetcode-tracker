# Runtime: 0 ms
# Memory: 12.5 MB

class Solution(object):
    def subsets(self, nums):
        ans = []
        curr = []

        def backtrack(i):
            if i == len(nums):
                ans.append(curr[:])
                return

            curr.append(nums[i])
            backtrack(i + 1)

            curr.pop()

            backtrack(i + 1)

        backtrack(0)
        return ans