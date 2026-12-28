

class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast = slow = dummy

        # Advance fast by n + 1 steps to maintain a gap of n nodes
        for _ in range(n + 1):
            fast = fast.next

        # Move both pointers until fast hits the end
        while fast is not None:
            fast = fast.next
            slow = slow.next

        # Delete the nth node from the end
        slow.next = slow.next.next
        return dummy.next