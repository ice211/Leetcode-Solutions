class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        hMap = {}
        totalPairs = 0

        for num in nums:
            totalPairs += hMap.get(num, 0)
            hMap[num] = hMap.get(num, 0) + 1

        return totalPairs