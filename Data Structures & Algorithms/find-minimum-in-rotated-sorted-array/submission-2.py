class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l, r = 0, len(nums)-1

        while l<=r:
            mid = (l+r) // 2

            if nums[mid] > nums[r]: # We are in left sorted portion, go right
                l = mid+1
            elif nums[mid] < nums[r]: # we are in right sorted portion go left
                r = mid
            else:
                return nums[l]