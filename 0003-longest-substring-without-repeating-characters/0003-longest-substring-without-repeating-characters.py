class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hSet = set()
        l, r, n = 0, 0, len(s) 
        longest = 0

        for r in range(n):
            while s[r] in hSet:
                hSet.remove(s[l])
                l += 1

            hSet.add(s[r])   
            longest = max(longest, len(hSet))
            
        return longest
