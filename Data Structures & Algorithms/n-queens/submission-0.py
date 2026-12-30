class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col=set()
        pos=set()
        neg=set()
        res=[]
        board=[['.']*n for i in range(n)]
        def dfs(r):
            if r==n:
                copy=[''.join(row) for row in board]
                res.append(copy)
                return 
            
            for c in range(n):
                if c in col or (r+c) in pos or (r-c) in neg:
                    continue 
                board[r][c]='Q'
                col.add(c)
                pos.add(r+c)
                neg.add(r-c)
                dfs(r+1)
                col.discard(c)
                pos.discard(r+c)
                neg.discard(r-c)
                board[r][c]='.'
        dfs(0)
        return res