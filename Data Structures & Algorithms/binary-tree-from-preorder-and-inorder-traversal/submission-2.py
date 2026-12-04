# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        self.idx_map={val:i for i, val in enumerate(inorder)}
        self.preorder=preorder
        self.pre_idx=0
        return self.dfs(0,len(inorder)-1)




    def dfs(self, left, right):
        if left > right:                      
            return None

        root_val = self.preorder[self.pre_idx]
        self.pre_idx += 1
        root = TreeNode(root_val)

        mid = self.idx_map[root_val]
        root.left = self.dfs(left, mid - 1)  
        root.right = self.dfs(mid + 1, right)
        return root