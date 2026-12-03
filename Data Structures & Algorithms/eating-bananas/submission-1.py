class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l,r =  1, max(piles)

        while l <= r:
            rate = (l+r) //2

            total=0
            for p in piles:
                total += math.ceil(p/rate)

            if total <= h: # valid rate but try to find a smaller rate
                r=rate-1
            else: # Not valid, need to find a bigger rate that is valid
                l=rate+1
        

        return l