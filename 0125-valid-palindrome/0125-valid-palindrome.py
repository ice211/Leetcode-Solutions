class Solution:
    def isPalindrome(self, s: str) -> bool:
        test = []
        for each in s:
            for char in each:
                if self.isAlphaNum(char):
                    test.append(char)
        
        l = 0
        r = len(test) - 1 

        while l<r:
            if test[l].lower() != test[r].lower():
                return False
            l += 1
            r -= 1
        return True
        
    def isAlphaNum(self, char):
        if (ord('a') <= ord(char) <= ord('z')) or (ord('A') <= ord(char) <= ord('Z')) or (ord('0') <= ord(char) <=ord('9')):
            return True
        return False