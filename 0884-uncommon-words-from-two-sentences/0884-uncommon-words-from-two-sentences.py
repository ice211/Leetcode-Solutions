class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        hMap = {}
        s1Arr = s1.split(' ')
        s2Arr = s2.split(' ')
        result = []

        for each in s1Arr:
            hMap[each] = hMap.get(each, 0)+1

        for each in s2Arr:
            hMap[each] = hMap.get(each, 0)+1
        
        for key, val in hMap.items():
            if val == 1:
                result.append(key)
        return result