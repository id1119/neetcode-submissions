# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.counter = 0
        self.dfs(root, root.val)
        return self.counter
    def dfs(self, root, currentMax):
        if root is None:
            return None
        if currentMax <= root.val:
            currentMax = root.val
            self.counter += 1
        left = root.left
        right = root.right
        return self.dfs(left,currentMax), self.dfs(right,currentMax)