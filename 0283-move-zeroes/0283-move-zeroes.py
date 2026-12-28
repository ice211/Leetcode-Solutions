class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l, r = 0, 0 
        while r < len(nums):
            if nums[l] == 0 and nums[r] != 0:
                nums[l] , nums[r] = nums[r], nums[l]
                l += 1 
                r += 1 
            elif nums[l] == nums[r] == 0:
                r += 1 
            elif nums[r] == 0 and nums[l] != 0:
                r += 1 
            else: #nums r is non zero and nums l is non zero as well
                l += 1
                r += 1
             
            

