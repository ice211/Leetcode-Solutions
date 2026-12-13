class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        first, last, freq = {},{},{}
        n = len(nums)  
        miniLength = float("inf")

        for i in range(n): #finding the first occurance of each number
            if nums[i] not in first:
                first[nums[i]] = i
        
        for i in range(n-1,-1,-1): #finding the last occurance of each number
            if nums[i] not in last:
                last[nums[i]] = i 
        
        for each in nums: #finding the frequency of each number
            freq[each] = freq.get(each,0)+1
        
        maxFrequency = max(freq.values()) #finding the number with the max. frequency

        for key, val in freq.items(): #find the minimum length with the number with maximum frequency
            if val == maxFrequency:
                distance = last[key] - first[key] + 1
                if distance < miniLength:
                    miniLength = distance
        
        return miniLength

        

        
