class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        hMap = defaultdict(list)
        result = []

        for word in strs: #check for every word in strs
            temp = sorted(word) #sort it 
            key = "".join(temp) #join it 
           
            if key in hMap: #check if the sorted word is in hMap
                hMap[key].append(word) #if the sorted word-key is in hMap, append the word in the hMap
            else:
                hMap[key] = [word] #if not, this adds the first "word"

        for key,val in hMap.items():
            result.append(val)

        return result