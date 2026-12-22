from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group_anagram = defaultdict(list)

        for each in strs:
            letter_counter = [0]*26
            for char in each:
                letter_counter[ord(char) - ord('a')] += 1

            key = tuple(letter_counter)    
            group_anagram[key].append(each)
        
        return list(group_anagram.values())
