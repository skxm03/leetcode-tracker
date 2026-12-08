# 78. Subsets

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Backtracking-blue) ![Topic](https://img.shields.io/badge/Topic-Bit_Manipulation-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 0 ms |
| Memory | 12.5 MB |
| Submission Date | 2026-12-08T19:44:25.932Z |
| Platform | leetcode |

## Problem Statement

<p>Given an integer array <code>nums</code> of <strong>unique</strong> elements, return <em>all possible</em> <span data-keyword="subset"><em>subsets</em></span> <em>(the power set)</em>.</p>

<p>The solution set <strong>must not</strong> contain duplicate subsets. Return the solution in <strong>any order</strong>.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**Example 2:**

```
Input: nums = [0]
Output: [[],[0]]
```

## Constraints

- <code>1 &lt;= nums.length &lt;= 10</code>
- <code>-10 &lt;= nums[i] &lt;= 10</code>
- All the numbers of&nbsp;<code>nums</code> are <strong>unique</strong>.

## Solution

```py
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
```

[View on LeetCode](https://leetcode.com/problems/subsets/)
