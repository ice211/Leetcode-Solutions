class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        l,r = 0,0
        summ = 0
        maximum_sum = float('-inf')

        while r < n:
            while (r-l+1) <= k:
                summ += nums[r]
                r += 1 
            maximum_sum = max(summ, maximum_sum)
            summ -= nums[l]
            l += 1 
        return maximum_sum/k
        


