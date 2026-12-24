class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        result = []
        for each in accounts:
            summ = 0
            for num in each:
                summ += num
            result.append(summ)
        return max(result)
