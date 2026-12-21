class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        store = []
        l = 0
        r = 0
        count = 1

        if len(s)<1:
                count = 0
        while r < len(s):
            while s[r] in store:
                store.remove(s[l])
                l += 1
            store.append(s[r])
            count = max(count, len(store))
            r+= 1 
        return count
            