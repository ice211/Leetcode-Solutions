class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        s = str(num)
        n = len(s)
        count = 0 
        l,r = 0, k-1

        while r < n:
            window = int(s[l:r+1])
            if window == 0:
                l += 1
                r += 1 
                continue

            if num%window == 0:
                count += 1 
            l+=1 
            r+=1
        return count


