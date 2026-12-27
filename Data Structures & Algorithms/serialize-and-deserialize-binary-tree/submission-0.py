# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Codec:

    def serialize(self, root):
        self.str = ""
        self.DFSSer(root)
        return self.str

    def deserialize(self, data):
        self.q = deque()
        self.root = 0
        data = data.split(",")
        for d in data:
            self.q.append(d)
        return self.DFSDes()

    def DFSSer(self, root):
        if root is None:
            self.str += ("null,")
            return None
        self.str += (str(root.val)+",")
        self.DFSSer(root.left)
        self.DFSSer(root.right)
    
    def DFSDes(self):
        if self.q[0] == "null" or not self.q:
            self.q.popleft()
            return None
        root = TreeNode(int(self.q[0]))
        self.q.popleft()
        root.left = self.DFSDes()
        root.right = self.DFSDes()
        return root
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()

# ans = deser.deserialize(ser.serialize(root))