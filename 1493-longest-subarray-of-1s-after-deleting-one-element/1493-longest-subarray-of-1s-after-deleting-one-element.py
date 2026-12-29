class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        counter = [0]*2
        l = 0
        max_window = 0

        for r in range(len(nums)):
            counter[nums[r]] += 1

            while counter[0] > 1:
                counter[nums[l]] -= 1 
                l += 1  

            window = counter[1]
            
            if counter[0] ==0:
                window -= 1 
            max_window = max(max_window, window)
        
        return max_window

