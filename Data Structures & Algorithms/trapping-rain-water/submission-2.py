class Solution:
    def trap(self, height: List[int]) -> int:
        # We know that water is limited by left and right boundaries, specifically how tall
        # We want to use two pointers at each side and only move one in if it is smaller than the other

        l, r = 0 , len(height) - 1
        maxL, maxR = height[l], height[r]

        water = 0
        while l<r:
            
            # if leftWall is smaller than rightWall, move left in and calculate how much water we can have
            if maxL < maxR:
                l+=1
                maxL = max(maxL, height[l]) # See if we have a new max wall heigth
                water += maxL - height[l] # Calculate how much water using left max barrier and curHeight
                
            else: #repeat but for right side
                r-=1
                maxR = max(maxR, height[r])
                water += maxR - height[r]
                

        return water