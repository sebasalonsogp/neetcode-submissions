class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # We know that we want the tallest barriers possible
        # Use two pointers
    
        l, r = 0 , len(heights)-1

        most = 0
        while l<r:
            curArea = (r-l) * min(heights[l],heights[r])
            most = max(most, curArea)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        return most