class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = 0
        max_length = 0 
        num_zeros = 0 

        for r in range(len(nums)):
            if nums[r] == 0:
                num_zeros += 1 

            while num_zeros > k:
                if nums[l] == 0:
                    num_zeros -= 1 
                l += 1

            length = r - l + 1 
            max_length = max(max_length, length)
        return max_length
        
         

             

