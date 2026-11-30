class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        hMap = {}
        resu = 0

        for each in nums:
            hMap[each] = hMap.get(each,0)+1
        
        for key, val in hMap.items():
            if val == 1:
                resu += key
        
        return resu
