class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row=len(grid)
        col=len(grid[0])
        INF=2147483647
        q=deque()

        for r in range(row):
            for c in range(col):
                if grid[r][c]==0:
                    q.append((r,c))
        
        while q:
            r,c=q.popleft()
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr,nc=r+dr,c+dc
                if nr<0 or nr>=row or nc<0 or nc>=col:
                    continue
                if grid[nr][nc]!=INF:
                    continue
                grid[nr][nc]=grid[r][c]+1
                q.append((nr,nc))
