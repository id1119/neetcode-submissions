# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.counter = k
        self.result = 0
        self.DFS(root)
        return self.result

    def DFS(self, root):
        if root is None:
            return None
        self.DFS(root.left)
        
        self.counter-=1
        if self.counter == 0:
            self.result = root.val
            return root.val

        self.DFS(root.right)
