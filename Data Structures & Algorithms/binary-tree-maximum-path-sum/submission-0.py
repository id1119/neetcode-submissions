# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.maxSum = root.val
        self.inorder(root, 0)
        return self.maxSum
    def inorder(self, root, currentSum):
        if root is None:
            return 0
        left = self.inorder(root.left, currentSum)
        right = self.inorder(root.right, currentSum)
        if left < 0:
            left = 0
        if right < 0:
            right = 0
        if left+right+root.val > self.maxSum:
            self.maxSum = left+right+root.val
        return max(left, right) + root.val