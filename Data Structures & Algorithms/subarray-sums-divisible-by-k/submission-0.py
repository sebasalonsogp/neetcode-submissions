class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        # prefix
        # at every iter we check if we found soemthing before with the same remainder
        # If so then we add that value to our count
        # Otherwise just add it to our dict


        pre = {0:1}
        curSum = 0
        cnt = 0
        for n in nums:
            curSum += n
            r = curSum % k
            if r in pre:
                cnt += pre.get(r)
                pre[r] += 1
            else:
                pre[r] = pre.get(r, 0) + 1
            


        return cnt