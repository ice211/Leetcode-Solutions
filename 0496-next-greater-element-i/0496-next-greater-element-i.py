class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        index_in_nums2 = {}
        result = []

        for i in range(len(nums2)):
            index_in_nums2[nums2[i]] = i

        for num in nums1:
            start = index_in_nums2[num] + 1
            next_greater = -1

            for j in range(start, len(nums2)):
                if nums2[j] > num:
                    next_greater = nums2[j]
                    break

            result.append(next_greater)

        return result