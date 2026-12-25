class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        
        hMap = {}
        data,result = [],[]
        for each in nums:
            hMap[each] = hMap.get(each,0)+1
        
        for key,val in hMap.items():
            data.append([val,-key])# -key because if the frequency is the same,normally it sorts the smaller value first. we need opposite this time
        
        data.sort()
        
        for each in data:
            frequency = each[0] 
            number = -each[1] #reverted back to the original

            for j in range(frequency):
                result.append(number)

        return result

        #TC - O(n logn)
        #SC - O(n)


