"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None # have to return a Optional['Node']
        store={}
        def dfs(node):
            if node.val in store:
                return store[node.val]
            copy=Node(node.val)
            store[node.val]=copy
            for each in node.neighbors:
                copy.neighbors.append(dfs(each))
            return copy
        return dfs(node)