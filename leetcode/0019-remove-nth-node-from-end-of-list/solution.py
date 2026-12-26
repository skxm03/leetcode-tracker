# Runtime: 0 ms
# Memory: 12.2 MB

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