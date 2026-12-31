class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        l,r = 0,0
        max_length = 0
        hMap = {}

        while r < len(s):
            hMap[s[r]] = hMap.get(s[r],0)+1

            while hMap[s[r]] > 2:
                hMap[s[l]] -= 1 
                l+= 1 

            length = r - l + 1 
            max_length = max(length, max_length)
            r+= 1 
        return max_length

            

