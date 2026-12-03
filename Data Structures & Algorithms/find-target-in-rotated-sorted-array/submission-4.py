class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r  = 0 , len(nums) -1

        while l<=r:

            m =  (l+r) //2
            if nums[m] == target:
                return m
            if nums[m] < nums[r]: # We are in right sorted portion
                if nums[m] < target <= nums[r]: # Target is in this right sorted portion
                    l = m+1 # here and right
                else: # Target is in left sorted portion
                    r = m - 1
            elif nums[m] > nums[r]: # target is in this left sorted arr
                if nums[l] <= target < nums[m]: # target is within current range of left sorted portion
                    r=m-1 # target is within this left range so set right barrier at mid
                else:
                    l=m+1 # target is not within this range search right
            else:
                return -1


        return -1