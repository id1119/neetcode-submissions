# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        left = self.binaryDFS(root.left, float('-inf'), root.val)
        right = self.binaryDFS(root.right, root.val, float('inf'))
        if left and right:
            return True
        return False    
    def binaryDFS(self, root, min, max):
        if root is None:
            return True
        left = root.left
        right = root.right
        if not min<root.val<max:
            return False
        left =  self.binaryDFS(root.left, min, root.val)
        right = self.binaryDFS(root.right, root.val, max)
        if left and right:
            return True
        return False
