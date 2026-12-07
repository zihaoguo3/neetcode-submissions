import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k=k
        self.nums=nums
        

    def add(self, val: int) -> int:
        ans=[]
        heapq.heappush(self.nums,val)
        for _ in range(self.k):
            heapq.heapify_max(self.nums)
            ans.append(heapq.heappop_max(self.nums))
        for each in ans:
            heapq.heappush(self.nums,each)
        return ans[-1]

