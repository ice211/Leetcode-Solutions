class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        result = []
        list1_dictionary, list2_dictionary = {}, {}
        index_sum_dictionary = {}
        index_sum = 0

        for i in range(len(list1)):
            list1_dictionary[list1[i]] = i 

        for j in range(len(list2)):
            list2_dictionary[list2[j]] = j

        for each in list1:
            if each in list2_dictionary:
                index_sum = list2_dictionary[each] + list1_dictionary[each]
                index_sum_dictionary[each] = index_sum
        
        least_index = min(index_sum_dictionary.values())
         
        for each in index_sum_dictionary:
            if index_sum_dictionary[each] == least_index:
                result.append(each)
        
        return(result)

