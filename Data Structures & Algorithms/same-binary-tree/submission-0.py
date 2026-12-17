# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        if p is None:
            return False
        if q is None:
            return False
        if p.val == q.val:
            pLeft = p.left
            pRight = p.right
            qLeft = q.left
            qRight = q.right
            left = self.isSameTree(pLeft,qLeft)
            right = self.isSameTree(pRight,qRight)
            if left == False or right == False:
                return False
            return True
        else:
            return False