class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        l, r = 0, 0
        s1_dictionary, s2_dictionary = {}, {}

        for each in s1:
            s1_dictionary[each] = s1_dictionary.get(each,0)+1 

        for r in range(len(s2)):
            s2_dictionary[s2[r]] = s2_dictionary.get(s2[r],0)+1 

            if r - l + 1 > k:
                s2_dictionary[s2[l]] -= 1 
                
                if s2_dictionary[s2[l]] == 0:
                    del s2_dictionary[s2[l]]
                l += 1 
            
        
            if r - l + 1 == k and s1_dictionary == s2_dictionary:
                    return True
            
        return False

            
