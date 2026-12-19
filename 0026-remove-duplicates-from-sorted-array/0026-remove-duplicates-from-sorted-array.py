class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l, r = 0, 1 
        k = 1
        n = len(nums)

        while r < n:
            if nums[l] != nums[r]:
                l+= 1 
                nums[l] = nums[r]
                k += 1
            r += 1 
           
            
        return k
