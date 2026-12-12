# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        while len(lists)>1:
            for i in range(0,len(lists), 2):
                if i+1 == len(lists):
                    break
                lists[i] = self.mergeTwoLists(lists[i],lists[i+1])
                lists[i+1] = None
            newList = []
            for head in lists:
                if head is not None:
                    newList.append(head)
            lists = newList
        if lists:
            return lists[0]
        else:
            return None

    def mergeTwoLists(self, l1, l2):
        dummy = ListNode()
        current = dummy
        while l1 is not None or l2 is not None:
            if l1 is None:
                current.next = l2
                l2 = l2.next
            elif l2 is None:
                current.next = l1
                l1 = l1.next
            elif l1.val<=l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        return dummy.next
    
