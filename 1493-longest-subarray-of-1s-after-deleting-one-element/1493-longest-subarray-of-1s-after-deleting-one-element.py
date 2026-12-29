class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        zero_position = -1 
        l = 0
        max_length = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                l = zero_position + 1 
                zero_position = r
            max_length = max(max_length, r - l)
        return max_length