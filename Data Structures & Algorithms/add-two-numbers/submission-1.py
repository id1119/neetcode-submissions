# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        if l1 == None:
            return l2
        elif l2 == None:
            return l1
        dummy = ListNode()
        current = dummy
        carry = 0
        while l1 is not None or l2 is not None:
            if l1 is None:
                l3 = l2.val + carry
                carry = 0
                l2 = l2.next
                if l3 >=10:
                    carry += 1
                    l3-=10
            elif l2 is None:
                l3 = l1.val + carry
                carry = 0
                l1 = l1.next
                if l3 >=10:
                    carry += 1
                    l3-=10
            else:
                l3 = l1.val + l2.val + carry
                carry = 0
                l1 = l1.next
                l2 = l2.next
                if l3 >=10:
                    carry += 1
                    l3-=10
            current.next = ListNode(l3)
            current = current.next
        if carry != 0:
            current.next = ListNode(carry)
            current = current.next
        return dummy.next