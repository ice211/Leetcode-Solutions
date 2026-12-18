class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        left_mult = [1]*n
        right_mult = [1]*n
        left, right = 1,1
        final = [0]*n

        for i in range(n):
            left_mult[i] = left
            left = left * nums[i]
        
        for j in range(n-1,-1,-1):
            right_mult[j] = right
            right = right * nums[j]
        
        for k in range(n):
            final[k] = right_mult[k] * left_mult[k]
        
        return final