from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams_dict = defaultdict(list)

        for each in strs:
            count = [0]*26
            for char in each:
                count[ord(char) - ord('a')] += 1 

            key = tuple(count)
            anagrams_dict[key].append(each)

        return list(anagrams_dict.values())