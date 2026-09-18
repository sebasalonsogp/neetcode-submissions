class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # l ptr buy day, r ptr sell day
        # buy low, sell high
        l, r= 0 , 1
        maxP=0
        while r<len(prices):

            if prices[r] > prices[l]:
                maxP = max(maxP, prices[r]-prices[l])
            else:
                l=r
            

            r+=1
        
        return maxP