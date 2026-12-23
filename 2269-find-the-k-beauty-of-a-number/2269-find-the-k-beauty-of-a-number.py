class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        digits = str(num)
        n = len(digits)
        count = 0

        for i in range(n-k+1):
            piece = int(digits[i:i+k])
            if piece != 0 and num % piece == 0:
                count += 1 
        return count
            