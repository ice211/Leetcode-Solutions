class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        stack = []
        finalStack = []

        for each in words:
            fingerprint = [0] * 26
            for char in each:
                fingerprint[ord(char) - ord('a')] += 1
            
            if not stack:
                stack.append(fingerprint)
                finalStack.append(each)
            elif stack and stack[-1] != fingerprint:
                stack.append(fingerprint)
                finalStack.append(each)
        
        return finalStack

