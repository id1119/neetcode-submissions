# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        fast = slow.next
        slow.next = None
        slow = head
        previous = None
        while fast is not None:
            nxt = fast.next
            fast.next = previous
            previous = fast
            fast = nxt
        fast = previous
        while fast is not None and slow is not None:
            nxt = slow.next
            slow.next = fast
            slow = slow.next
            fast = fast.next
            slow.next = nxt
            slow = slow.next

