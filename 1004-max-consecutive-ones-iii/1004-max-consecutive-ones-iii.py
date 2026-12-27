class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n = len(nums)
        l = 0
        max_length = 0
        num_zeros = 0
            
        for r in range(n):
            if nums[r] == 0:
                num_zeros += 1 

            while num_zeros > k:
                if nums[l] == 0:
                    num_zeros -= 1 
                l+=1

            w = r - l + 1 
            max_length = max(max_length,w)
                
        return max_length