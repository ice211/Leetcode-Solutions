class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        result = []
        set1 = set(nums1)
        set2 = set(nums2)
        temp1 = []
        temp2 = []

        for each in set1:
            if each not in set2:
                temp1.append(each)
        result.append(temp1)

        for each in set2:
            if each not in set1:
                temp2.append(each)
        result.append(temp2)
        return result
        