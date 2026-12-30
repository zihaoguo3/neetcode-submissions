class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        count=0
        visited=set()
        def dfs(r,c):
            if r>=row or r<0 or c>=col or c<0:
                return 0
            if grid[r][c]==0:
                return 0
            if (r,c) in visited:
                return 0
            visited.add((r,c))
            area=1
            area+=dfs(r+1,c)
            area+=dfs(r-1,c)
            area+=dfs(r,c+1)
            area+=dfs(r,c-1)
            return area
        for r in range(row):
            for c in range(col):
                if grid[r][c]==1 and (r,c) not in visited:
                    count=max(count,dfs(r,c))
        return count
        