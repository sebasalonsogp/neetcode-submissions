class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = curSum = 0
        pre = {0:1}

        for num in nums:
            curSum += num
            if curSum - k in pre:
                res += pre.get(curSum - k)
            
            pre[curSum] = pre.get(curSum, 0) + 1
        
        return res