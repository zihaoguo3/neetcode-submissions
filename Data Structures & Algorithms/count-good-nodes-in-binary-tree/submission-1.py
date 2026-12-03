# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        q=collections.deque()
        res=0
        q.append([root,root.val])
        while q:
            node,mx=q.pop()
            if node.val>=mx:
                res+=1
            mx=max(mx,node.val)
            if node.left:q.append([node.left,mx])
            if node.right:q.append([node.right,mx])
        return res
        