class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        check = []
        counter = 0
        

        for i in range(len(s)):
            repeating=set(s[i:i+3])

            if len(repeating) == 3:
                counter += 1 
        return counter