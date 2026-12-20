# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        left = root.left
        right = root.right
        if root.val < q.val and root.val < p.val:
            return self.lowestCommonAncestor(right, p , q)
        elif root.val > q.val and root.val > p.val:
            return self.lowestCommonAncestor(left, p , q)
        else:
            return root