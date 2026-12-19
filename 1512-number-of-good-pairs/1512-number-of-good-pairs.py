class Solution:

    def numIdenticalPairs(self, nums: list[int]) -> int:
        
        hMap = {}
        total = 0
        for each in nums:
            hMap[each] = hMap.get(each,0)+1

        for key,val in hMap.items():
            total += val * (val - 1) // 2
            
        return total