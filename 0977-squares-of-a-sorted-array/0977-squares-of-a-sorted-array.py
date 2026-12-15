class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l= 0
        r = len(nums) - 1 
        resu = []

        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                resu.append(nums[l]**2)
                l += 1 
            else:
                resu.append(nums[r]**2)
                r -= 1
        resu.reverse()
        return resu