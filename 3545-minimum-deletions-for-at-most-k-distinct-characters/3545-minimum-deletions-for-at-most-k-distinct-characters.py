class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hMap = {}
        count = 0
        frequency = []

        for each in s:
            hMap[each] = hMap.get(each,0)+1
        
        for key, val in hMap.items():
            frequency.append(val)
        
        frequency.sort(reverse = True)
        
        while len(frequency) > k:
            removed = frequency.pop()
            count += removed
        return count 



