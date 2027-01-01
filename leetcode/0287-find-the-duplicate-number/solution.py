# Runtime: 36 ms
# Memory: 20.8 MB

# class Solution(object):
#     def findDuplicate(self, nums):
#         nums.sort()
#         for i in range(len(nums)-1):
#             if nums[i] == nums[i+1]:
#                 return nums[i]
        
class Solution(object):
    def findDuplicate(self, nums):
        slow = 0
        fast = 0

        # Find intersection inside the cycle
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # Find cycle entrance
        slow = 0

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
        