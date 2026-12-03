class Solution:
    def search(self, nums: List[int], target: int) -> int:
        

        l, r = 0, len(nums)-1

        while l<=r:
            mid = (l+r) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < nums[r]:
                if nums[mid] < target <= nums[r]:
                    l+=1
                else:
                    r-=1
            elif nums[mid] > nums[r]: # Left sorted portion
                if nums[l] <= target < nums[mid]:
                    r-=1
                else:
                    l+=1
            else:
                return -1
        

        return -1
