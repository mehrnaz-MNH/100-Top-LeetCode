from typing import *
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        node_list = []

        def dfs(root , node_list):
            if not root :
                return
            node_list.append(root.val)
            dfs(root.left , node_list)
            dfs(root.right , node_list)

        dfs(root , node_list)
        return node_list
