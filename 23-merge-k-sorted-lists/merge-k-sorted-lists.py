import heapq
from typing import List, Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        
        # Push the head of each non-empty list: (val, unique_index, node)
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        
        dummy = ListNode(0)
        curr = dummy
        uid = len(lists)
        
        while heap:
            _, _, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next
            
            if node.next:
                uid += 1
                heapq.heappush(heap, (node.next.val, uid, node.next))
        
        return dummy.next