class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Use two pointers
        # At each step calculate water which is min(h[l],h[r]) * (r-l)
        # Move which ever pointer is the smaller (since we are trying to maximize height)


        l, r = 0, len(heights)-1
        maxArea = 0
        while l<r:
            curArea = min(heights[l],heights[r]) * (r-l)
            maxArea = max(maxArea, curArea)

            if heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
        
        return maxArea

