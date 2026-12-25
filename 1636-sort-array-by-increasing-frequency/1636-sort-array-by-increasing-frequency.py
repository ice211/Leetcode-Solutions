class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        hMap = {}
        valu, result = [] , []
        #frequency = 0

        for each in nums:
            hMap[each] = hMap.get(each,0)+1
        
        for key, vals in hMap.items():
            valu.append((vals,-key))
        
        valu.sort()

        for each in valu:
            frequency = each[0]
            for i in range(frequency):
                result.append(-each[1])
        return result
        
        