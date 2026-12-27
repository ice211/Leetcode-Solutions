class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        count_dictionary = defaultdict(list)
        
        for each in strs:
            fingerprint = [0]* 26
            for char in each:
                fingerprint[ord(char) - ord('a')] += 1 
        
            key = tuple(fingerprint)
            count_dictionary[key].append(each)
        
        return list(count_dictionary.values())

