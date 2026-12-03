# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return self.dfs(root,p,q)
        
    
    def dfs(self,node,p,q):
        if p.val<node.val and q.val<node.val:
            return self.dfs(node.left,p,q)
        if p.val>node.val and q.val>node.val:
            return self.dfs(node.right,p,q)
        else:
            return node