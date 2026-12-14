class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        leftPass = [1] * len(nums)
        rightPass = [1] * len(nums)
        final = []
        left, right = 1, 1 

        for i in range(len(nums)):
            leftPass[i] = left
            left *= nums[i]
        
        for j in range(len(nums) - 1, -1, -1):
            rightPass[j] = right
            right *= nums[j]
        
        for k in range(len(nums)):
            final.append(leftPass[k] * rightPass[k])
        
        return final
