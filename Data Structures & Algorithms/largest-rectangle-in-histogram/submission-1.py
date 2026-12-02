class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        ans=0
        for i,height in enumerate(heights):
            start=i
            while stack and stack[-1][1]>height:
                idx,h=stack.pop()
                area=h*(i-idx)
                ans=max(ans,area)
                start=idx
            stack.append([start,height])
        n=len(heights)
        for idx, h in stack:
            area=h*(n-idx)
            ans=max(ans,area)
        return ans

            





