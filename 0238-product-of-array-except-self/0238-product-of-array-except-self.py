class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left_pass = [1]*len(nums)
        right_pass = [1]*len(nums)
        left, right = 1,1
        final = [0] * len(nums)

        for i in range(len(nums)):
            left_pass[i] = left
            left *= nums[i]
        
        for j in range(len(nums) -1, -1,-1):
            right_pass[j] = right
            right *= nums[j]
        
        for k in range(len(nums)):
            final[k] = left_pass[k] * right_pass[k]
        
        return final