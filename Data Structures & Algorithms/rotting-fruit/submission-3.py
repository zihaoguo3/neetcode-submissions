class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        q=deque()
        res_time=0
        fresh=0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==2:
                    q.append((r,c,0))
                elif grid[r][c]==1:
                    fresh+=1
            
        while q:
            r,c,time=q.popleft()
            res_time=max(time,res_time)
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for dr, dc in directions:
                nr, nc=r+dr, c+dc
                if nr>=row or nr<0 or nc>=col or nc<0:
                    continue
                if grid[nr][nc]==0 or grid[nr][nc]==2:
                    continue
                if grid[nr][nc]==1:
                    fresh-=1
                    grid[nr][nc]=2
                q.append((nr,nc,time+1))
        if fresh>=1:
            return -1
        return res_time
        
