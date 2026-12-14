class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        hMapList1, hMapList2 = {}, {}
        indexSum = 0
        minIndexSum = float('inf')
        final = []

        for i in range(len(list1)):
            if list1[i] not in hMapList1:
                hMapList1[list1[i]] = i
        
        for j in range(len(list2)):
            if list2[j] not in hMapList2:
                hMapList2[list2[j]] = j
        
        for each in list1:
            if each not in hMapList2:
                continue
            else:
                indexSum = hMapList1[each] + hMapList2[each]
            
            if indexSum < minIndexSum:
                minIndexSum = indexSum
                final = []
                final.append(each)
            elif indexSum == minIndexSum:
                final.append(each)
        return final

            
            