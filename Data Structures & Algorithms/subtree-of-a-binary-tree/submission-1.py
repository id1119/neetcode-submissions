# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if subRoot is None and root is None:
            return True
        if subRoot is None or root is None:
            return False
        if root.val == subRoot.val:
            if self.isSameTree(root, subRoot):
                return True
        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)
        if left or right:
            return True
        return False
    def isSameTree(self, root, subRoot):
        if subRoot is None and root is None:
            return True
        if subRoot is None or root is None:
            return False
        if subRoot.val == root.val:
            left = self.isSameTree(root.left, subRoot.left)
            right = self.isSameTree(root.right, subRoot.right)
            if left and right:
                return True
            return False
        else:
            return False