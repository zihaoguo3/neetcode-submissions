class TriesNode:
    def __init__(self):
        self.children={}
        self.end=False
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root=TriesNode()
        for word in words:
            cur=root
            for w in word:
                if w not in cur.children:
                    cur.children[w]=TriesNode()
                cur=cur.children[w]
            cur.end=True
        
        row, col=len(board), len(board[0])
        visited=set()
        res=set()

        def dfs(r,c,node,path):
            if r>=row or r<0 or c>=col or c<0:
                return
            if (r,c) in visited:
                return
            letter=board[r][c]
            if letter not in node.children:
                return
            node=node.children[letter]
            path+=letter
            if node.end:
                res.add(path)
            visited.add((r,c))
            dfs(r+1,c,node,path)
            dfs(r-1,c,node,path)
            dfs(r,c+1,node,path)
            dfs(r,c-1,node,path)
            visited.discard((r,c))

        for r in range(row):
            for c in range(col):
                dfs(r,c,root,"")
        return list(res)




        