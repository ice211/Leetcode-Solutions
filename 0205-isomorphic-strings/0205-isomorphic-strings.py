class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dictST, dictTS = {}, {}

        for i in range(len(s)):
            if s[i] not in dictST:
                dictST[s[i]] = t[i]
            if s[i] in dictST and dictST[s[i]] != t[i]: #s[i] is already in the dictionary. already assigned a val. I need t o check if the already assigned val and the value I am about to add is same.
                return False
            
        
        for j in range(len(t)):
            if t[j] not in dictTS:
                dictTS[t[j]] = s[j]
            
            if t[j] in dictTS and dictTS[t[j]] != s[j]:
                return False
        
        return True
                
        