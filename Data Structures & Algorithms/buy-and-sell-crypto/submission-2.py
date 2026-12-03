class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # 2 pts, any time we find a short sell day sell that day, calculating profit at every time

        l,r = 0, 1
        
        maxP = 0

        for i in range(1,len(prices)):
            curP = prices[r] - prices[l]
            maxP = max(maxP, curP)
            if prices[l] > prices[r]:
                l=r
            
            r+=1
        
        return maxP