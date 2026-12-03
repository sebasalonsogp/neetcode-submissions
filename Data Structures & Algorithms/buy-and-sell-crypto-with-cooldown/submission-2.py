class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def dfs(i,buying):
            if i>=len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i,buying)]
            

            cooldown = dfs(i+1, buying) #propagate state (buying/selling)

            if buying:
                buy = dfs(i+1, False) - prices[i] # bought so now we have to sell or cooldown next day
                dp[(i,buying)] = max(buy, cooldown)
            else: # selling
                sell = dfs(i+2, True) + prices[i] #selling so 1 mandatory cool down and we either buy or cd next day
                dp[(i,buying)] =  max(sell,cooldown)

            return dp[(i,buying)]

        return dfs(0,True)