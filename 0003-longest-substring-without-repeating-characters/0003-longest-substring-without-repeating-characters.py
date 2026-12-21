class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        store = set()
        l = 0
        r = 0 
        longest = 0
    
        while r<len(s):
            while s[r] in store:
                store.remove(s[l])
                l += 1
            store.add(s[r])
            longest = max(longest, len(store))
            r+=1
        return longest


             

