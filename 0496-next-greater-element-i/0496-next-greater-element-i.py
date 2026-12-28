class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums2_dict = {}
        result = []

        for i in range(len(nums2)):
            nums2_dict[nums2[i]] = i
        
        for each in nums1:
            next_greater = - 1
            
            starting_index = nums2_dict[each]

            for j in range(starting_index, len(nums2)):
                if nums2[j] > each:
                        next_greater = nums2[j]
                        break
            result.append(next_greater)
        
        return result 