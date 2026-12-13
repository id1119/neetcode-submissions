# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        rightPrev = head
        left = head
        last = None
        for i in range(k-1):
            rightPrev = rightPrev.next
        right = rightPrev.next
        self.reverseList(left, right)
        last = left
        left = right
        head = rightPrev
        while right is not None:
            for i in range(k):
                if right == None:
                    return rightPrev
                if i == k-1:
                    last.next = right
                right = right.next
            self.reverseList(left,right)
            last = left
            left = right
        return rightPrev
    def reverseList(self, head, last):
        current = head
        previous = last
        while current is not last:
            nxt = current.next
            current.next = previous 
            previous = current  
            current = nxt