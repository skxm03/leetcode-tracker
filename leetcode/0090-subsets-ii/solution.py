# Runtime: 1 ms
# Memory: 12.3 MB

class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()

        ans = []
        curr = []

        def backtrack(start):
            ans.append(curr[:])

            for i in range(start, len(nums)):

                if i > start and nums[i] == nums[i - 1]:
                    continue

                curr.append(nums[i])
                backtrack(i + 1)
                curr.pop()

        backtrack(0)
        return ans