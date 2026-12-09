class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        ans=[]
        ans_num=-1
        for number in nums:
            heapq.heappush_max(ans,number)
        for _ in range(k):
            ans_num=heapq.heappop_max(ans)
        return ans_num
            
