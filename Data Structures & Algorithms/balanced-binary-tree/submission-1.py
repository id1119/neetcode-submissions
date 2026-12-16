# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.balance = True
        self.deepestNode(root)
        return self.balance
    def deepestNode(self,root):
        if root is None:
            return 0
        left = self.deepestNode(root.left)
        right = self.deepestNode(root.right)
        if abs(left-right) > 1:
            self.balance = False
        return max(left,right) + 1