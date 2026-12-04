# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.ans=[]
        self.dfs(root,k)
        return self.ans[k-1]

    def dfs(self,node,k):
        if not node:
            return
        self.dfs(node.left,k)
        self.ans.append(node.val)
        self.dfs(node.right,k)