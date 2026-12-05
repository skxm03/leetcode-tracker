# 718. Maximum Length of Repeated Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Sliding_Window-blue) ![Topic](https://img.shields.io/badge/Topic-Rolling_Hash-blue) ![Topic](https://img.shields.io/badge/Topic-Hash_Function-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 5498 ms |
| Memory | 91.2 MB |
| Submission Date | 2026-12-05T12:06:14.055Z |
| Platform | leetcode |

## Problem Statement

<p>Given two integer arrays <code>nums1</code> and <code>nums2</code>, return <em>the maximum length of a subarray that appears in <strong>both</strong> arrays</em>.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: nums1 = [1,2,3,2,1], nums2 = [3,2,1,4,7]
Output: 3
Explanation: The repeated subarray with maximum length is [3,2,1].
```

**Example 2:**

```
Input: nums1 = [0,0,0,0,0], nums2 = [0,0,0,0,0]
Output: 5
Explanation: The repeated subarray with maximum length is [0,0,0,0,0].
```

## Constraints

- <code>1 &lt;= nums1.length, nums2.length &lt;= 1000</code>
- <code>0 &lt;= nums1[i], nums2[i] &lt;= 100</code>

## Solution

```py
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

        

        
```

[View on LeetCode](https://leetcode.com/problems/maximum-length-of-repeated-subarray/)
