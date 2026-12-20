class Solution:
    def firstUniqChar(self, s: str) -> int:
        hMap = {}

        for each in s:
            hMap[each] = hMap.get(each,0)+1

        for i in range(len(s)):
            if hMap[s[i]] == 1:
                return i
        return -1
          