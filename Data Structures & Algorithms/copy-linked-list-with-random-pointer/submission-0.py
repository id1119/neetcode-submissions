"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dictionary = {}
        if head is None:
            return None
        headCopy = Node(head.val)
        copy = headCopy
        original = head
        while original is not None:
            dictionary[original] = copy
            original = original.next
            if original is not None:
                copy.next = Node(original.val)
                copy = copy.next
            else:
                copy.next = None
        copy = headCopy
        original = head
        while original is not None:
            if original.random is not None:
                copy.random = dictionary[original.random]
            original = original.next
            copy = copy.next
        return headCopy