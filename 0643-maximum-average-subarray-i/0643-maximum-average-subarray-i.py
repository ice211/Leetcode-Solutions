class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l = 0
        r = 0
        n = len(nums) 
        s = 0 
        maxav = float('-inf')

        while r < n:
            while (r -l)+ 1 <=k:
                s += nums[r]
                r += 1 
                
            av = s / k
            maxav = max(av,maxav)

            s = s - nums[l]
            l += 1 
        
        return maxav
   