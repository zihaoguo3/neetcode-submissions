# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.ans=[]
        self.dfs(root)
        self.ans.sort()
        return self.ans[k-1]
    



    def dfs(self,node):
        if not node:
            return
        self.ans.append(node.val)
        self.dfs(node.left)
        self.dfs(node.right)
        
        