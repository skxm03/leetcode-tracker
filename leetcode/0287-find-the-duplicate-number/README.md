# 287. Find the Duplicate Number

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Two_Pointers-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Bit_Manipulation-blue) ![Topic](https://img.shields.io/badge/Topic-Pigeonhole_Principle-blue) ![Topic](https://img.shields.io/badge/Topic-Floyd's_Cycle_Finding_Algorithm-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 36 ms |
| Memory | 20.8 MB |
| Submission Date | 2027-01-01T18:10:55.843Z |
| Platform | leetcode |

## Problem Statement

<p>Given an array of integers <code>nums</code> containing&nbsp;<code>n + 1</code> integers where each integer is in the range <code>[1, n]</code> inclusive.</p>

<p>There is only <strong>one repeated number</strong> in <code>nums</code>, return <em>this&nbsp;repeated&nbsp;number</em>.</p>

<p>You must solve the problem <strong>without</strong> modifying the array <code>nums</code>&nbsp;and using only constant extra space.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: nums = [1,3,4,2,2]
Output: 2
```

**Example 2:**

```
Input: nums = [3,1,3,4,2]
Output: 3
```

**Example 3:**

```
Input: nums = [3,3,3,3,3]
Output: 3
```

## Constraints

- <code>1 &lt;= n &lt;= 10<sup>5</sup></code>
- <code>nums.length == n + 1</code>
- <code>1 &lt;= nums[i] &lt;= n</code>
- All the integers in <code>nums</code> appear only <strong>once</strong> except for <strong>precisely one integer</strong> which appears <strong>two or more</strong> times.

## Solution

```py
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
        
```

[View on LeetCode](https://leetcode.com/problems/find-the-duplicate-number/)
