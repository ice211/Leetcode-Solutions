class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_dictionary = {}

        for each in s:
            count_dictionary[each] = count_dictionary.get(each,0)+1
        
        for each in t:
            if each not in count_dictionary:
                return False
            else:
                count_dictionary[each] -= 1 
        
        for key, val in count_dictionary.items():
            if val != 0:
                return False
        return True
             