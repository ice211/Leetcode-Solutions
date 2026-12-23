class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        l = 0
        r = 0
        count = 0
        maxi = 0

        while r < len(s):
            while r - l + 1 <= k:
                if s[r] in "aeiou":
                    count += 1
                r += 1

            maxi = max(maxi, count)

            if s[l] in "aeiou":
                count -= 1
            l += 1

        return maxi