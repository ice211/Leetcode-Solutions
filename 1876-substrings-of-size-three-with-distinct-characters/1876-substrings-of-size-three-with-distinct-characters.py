class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        n = len(s)
        counter = 0

        for r in range(0,n):
            hSet = set(s[r:r+3])

            if len(hSet)== 3:
                counter += 1
      
        return counter