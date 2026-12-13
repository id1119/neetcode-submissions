# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        current = head
        previous = None
        while current is not None:
            nxt = current.next
            current.next = previous
            previous = current
            current = nxt
            if nxt is None:
                head = current
                return previous
        