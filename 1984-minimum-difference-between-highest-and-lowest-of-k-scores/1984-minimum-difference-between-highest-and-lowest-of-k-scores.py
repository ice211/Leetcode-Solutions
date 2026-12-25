class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        nums.sort()
        l = 0
        r = k -1 
        difference = 0
        mini_difference = float('inf')

        while r < len(nums):
            difference = nums[r] - nums[l]
            mini_difference = min(mini_difference, difference)
            l += 1 
            r += 1 
        return mini_difference 
            
            
                
                