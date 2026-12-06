class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        l = 0 
        r = n - 1 

        while l<= r:
            mid = (l + r)//2

            if nums[mid] < nums[r]:
                #smallest = mid
                r = mid
            else:
                l = mid + 1 
        return nums[r]