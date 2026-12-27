class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        result = []
        list1_dictionary = {}
        index_sum = 0
        min_index_sum = float('inf')

        for i in range(len(list1)):
            list1_dictionary[list1[i]] = i 

        for j in range(len(list2)):
            if list2[j] in list1_dictionary:
                index_sum = list1_dictionary[list2[j]] + j

                if index_sum == min_index_sum:
                    result.append(list2[j])

                elif index_sum < min_index_sum:
                    min_index_sum = index_sum
                    result = []
                    result.append(list2[j])  

        return(result)

