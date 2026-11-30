class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:

        hMap = {}
        result = []
        mini = float('inf')

        for i in range(len(list1)):
                hMap[list1[i]] = i
        
        for j in range(len(list2)):
            if list2[j] in hMap:
                summ = j + hMap[list2[j]]
                
                if summ < mini:
                    mini = summ
                    result = [list2[j]]
                    
                elif summ == mini:
                    result.append(list2[j])
        return result