class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans=[]
        for point in points:
            x,y=point[0],point[1]
            dist=x**2+y**2
            heapq.heappush_max(ans,[dist,[x,y]])
            if len(ans)>k:
                heapq.heappop_max(ans)
        return [cord for _, cord in ans]


            

        