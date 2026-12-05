# 673. Number of Longest Increasing Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Indexed_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Segment_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Longest_Increasing_Subsequence-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 760 ms |
| Memory | 12.4 MB |
| Submission Date | 2026-12-05T13:22:35.541Z |
| Platform | leetcode |

## Problem Statement

<p>Given an integer array&nbsp;<code>nums</code>, return <em>the number of longest increasing subsequences.</em></p>

<p><strong>Notice</strong> that the sequence has to be <strong>strictly</strong> increasing.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: nums = [1,3,5,4,7]
Output: 2
Explanation: The two longest increasing subsequences are [1, 3, 4, 7] and [1, 3, 5, 7].
```

**Example 2:**

```
Input: nums = [2,2,2,2,2]
Output: 5
Explanation: The length of the longest increasing subsequence is 1, and there are 5 increasing subsequences of length 1, so output 5.
```

## Constraints

- <code>1 &lt;= nums.length &lt;= 2000</code>
- <code>-10<sup>6</sup> &lt;= nums[i] &lt;= 10<sup>6</sup></code>
- The answer is guaranteed to fit inside a 32-bit integer.

## Solution

```py
class Solution(object):
    def findNumberOfLIS(self, nums):
        n = len(nums)

        dp = [1] * n
        count = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        count[i] = count[j]

                    elif dp[j] + 1 == dp[i]:
                        count[i] += count[j]

        max_len = max(dp)
        ans = 0

        for i in range(n):
            if dp[i] == max_len:
                ans += count[i]

        return ans
```

[View on LeetCode](https://leetcode.com/problems/number-of-longest-increasing-subsequence/)
