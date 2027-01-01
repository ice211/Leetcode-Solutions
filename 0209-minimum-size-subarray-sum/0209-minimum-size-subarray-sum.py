class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        #[2   3   1   2   4   3 ] sum = 8
        # l
        #              r
    
        l, r = 0, 0
        mini_len = float('inf')
        summ = 0 
        while r < len(nums):
            summ += nums[r]

            while summ >= target:
                window_length = r - l + 1 
                mini_len = min(window_length, mini_len)
                summ -= nums[l]
                l += 1
            r += 1

        if mini_len == float('inf'): return 0

        return mini_len