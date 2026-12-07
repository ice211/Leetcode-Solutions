class Solution():
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l, r = 0, 0
        n = len(nums)
        summ = 0
        maxAverage = float("-inf")

        while r < n:

            while (r - l) + 1 <= k:
                summ += nums[r]
                r += 1

            average = summ / k
            maxAverage = max(maxAverage, average)
            summ = summ - nums[l]

            l += 1

        return maxAverage
