# 1312. Minimum Insertion Steps to Make a String Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 732 ms |
| Memory | 28 MB |
| Submission Date | 2026-12-06T09:31:05.619Z |
| Platform | leetcode |

## Problem Statement

<p>Given a string <code>s</code>. In one step you can insert any character at any index of the string.</p>

<p>Return <em>the minimum number of steps</em> to make <code>s</code>&nbsp;palindrome.</p>

<p>A&nbsp;<b>Palindrome String</b>&nbsp;is one that reads the same backward as well as forward.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: s = "zzazz"
Output: 0
Explanation: The string "zzazz" is already palindrome we do not need any insertions.
```

**Example 2:**

```
Input: s = "mbadm"
Output: 2
Explanation: String can be "mbdadbm" or "mdbabdm".
```

**Example 3:**

```
Input: s = "leetcode"
Output: 5
Explanation: Inserting 5 characters the string becomes "leetcodocteel".
```

## Constraints

- <code>1 &lt;= s.length &lt;= 500</code>
- <code>s</code> consists of lowercase English letters.

## Solution

```py
class Solution:
    def minInsertions(self, s):
        n = len(s)
        dp = [[-1] * n for _ in range(n)]

        def solve(i, j):
            if i >= j:
                return 0

            if dp[i][j] != -1:
                return dp[i][j]

            if s[i] == s[j]:
                dp[i][j] = solve(i + 1, j - 1)
            else:
                dp[i][j] = 1 + min(
                    solve(i + 1, j),
                    solve(i, j - 1)
                )

            return dp[i][j]

        return solve(0, n - 1)
```

[View on LeetCode](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/)
