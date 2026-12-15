class Solution:
    def isPalindrome(self, s: str) -> bool:
        #for this question, the first thing we need to do is to figure out how to remove the unnecessay elements. It needs to be alphanumerical. I am going to make a function that will return true only if the input is alphanumerical. It is going to take "each" character from our input "s" and check.
        l, r = 0, len(s) - 1 
        while l < r :
            if not self.isAlphaNumerical(s[l]):
                l+=1
                continue 
            
            if not self.isAlphaNumerical(s[r]):
                r-=1
                continue 
            
            if s[l].lower() != s[r].lower():
                return False
            l += 1 
            r -= 1 
        return True

            
    def isAlphaNumerical(self, e):
        if (ord('a') <= ord(e) <=ord('z') or ord('A') <= ord(e) <=ord('Z') or ord('0') <= ord(e) <=ord('9')):
            return True
       