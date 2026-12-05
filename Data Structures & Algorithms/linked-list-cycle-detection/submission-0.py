# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        s = set()
        current = head
        while current is not None:
            nxt = current.next
            if nxt in s:
                return True
            s.add(nxt)
            current = current.next
        return False