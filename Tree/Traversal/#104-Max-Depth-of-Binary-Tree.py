from typing import *
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None :
            return 0

        q = []
        depth = 0
        q.append(root)

        while q :
            depth += 1
            for _ in range(len(q)):
              curr_node = q.pop(0)
              if curr_node.left is not None :
                  q.append(curr_node.left)
              if curr_node.right is not None :
                  q.append(curr_node.right)


        return depth

