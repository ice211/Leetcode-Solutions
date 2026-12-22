class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hMap = {}

        for each in s:
            hMap[each] = hMap.get(each,0)+1
        
        for each in t:
            if each not in hMap:
                return False
            else:
                hMap[each] -= 1 
        
        for val in hMap.values():
            if val != 0:
                return False

        return True
            