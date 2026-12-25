# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preIndex = 0
        self.indexes = {}

        for index, node in enumerate(inorder):
            self.indexes[node] = index

        return self.dfs(preorder, 0, len(inorder) - 1)

    def dfs(self, preorder, left, right):
        if left > right:
            return None

        root = TreeNode(preorder[self.preIndex])
        self.preIndex += 1
        rootIndex = self.indexes[root.val]

        root.left = self.dfs(preorder, left, rootIndex - 1)
        root.right = self.dfs(preorder, rootIndex + 1, right)

        return root