class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        leftSweep, rightSweep = {}, {}
        frequency = {}
        n = len(nums)
        maxFrequency = 0
        shortest = float('inf')

        for each in nums:
            frequency[each] = frequency.get(each, 0) + 1 
        for i in range(n):
            leftSweep[nums[i]] = i
        for j in range(n-1,-1,-1):
            rightSweep[nums[j]] = j
        
        maxFrequency = max(frequency.values())
        
        for each in nums:
            if frequency[each] == maxFrequency:
                length = leftSweep[each] - rightSweep[each] + 1 
                if length < shortest:
                    shortest = length
        
        return shortest
        

        
