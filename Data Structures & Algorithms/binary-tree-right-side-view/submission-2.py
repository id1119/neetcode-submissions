# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        output = []
        if root is None:
            return []
        while q:
            output.append(q[-1].val)
            for _ in range(len(q)):
                root = q.popleft()
                if root.left is not None:
                    q.append(root.left)
                if root.right is not None:
                    q.append(root.right)
        return output
                        