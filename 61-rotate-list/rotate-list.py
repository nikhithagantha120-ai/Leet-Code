# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next or k == 0:
            return head

        # Compute length and find the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        # Effective rotations needed
        k %= length
        if k == 0:
            return head

        # Connect tail to head to form a circle
        tail.next = head

        # Move to the new tail: (length - k - 1) steps from head
        new_tail = head
        for _ in range(length - k - 1):
            new_tail = new_tail.next

        new_head = new_tail.next
        new_tail.next = None
        return new_head