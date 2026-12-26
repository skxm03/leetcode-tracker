# 19. Remove Nth Node From End of List

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Linked_List-blue) ![Topic](https://img.shields.io/badge/Topic-Two_Pointers-blue) ![Language](https://img.shields.io/badge/Language-python-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 0 ms |
| Memory | 12.2 MB |
| Submission Date | 2026-12-26T20:09:16.123Z |
| Platform | leetcode |

## Problem Statement

<p>Given the <code>head</code> of a linked list, remove the <code>n<sup>th</sup></code> node from the end of the list and return its head.</p>

<p>&nbsp;</p>

## Examples

**Example 1:**

```
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
```

**Example 2:**

```
Input: head = [1], n = 1
Output: []
```

**Example 3:**

```
Input: head = [1,2], n = 1
Output: [1]
```

## Constraints

- The number of nodes in the list is <code>sz</code>.
- <code>1 &lt;= sz &lt;= 30</code>
- <code>0 &lt;= Node.val &lt;= 100</code>
- <code>1 &lt;= n &lt;= sz</code>

## Solution

```py
class Solution(object):
    def removeNthFromEnd(self, head, n):
        length = 0
        curr = head

        # Calculate length
        while curr:
            length += 1
            curr = curr.next

        # Handle removing the head
        if length == n:
            return head.next

        # Reach node before the target
        curr = head
        for _ in range(length - n - 1):
            curr = curr.next

        curr.next = curr.next.next

        return head
```

[View on LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
