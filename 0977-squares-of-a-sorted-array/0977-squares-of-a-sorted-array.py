class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums) 
        l = 0
        r = n - 1 
        final = []

        while l <= r:
            if abs(nums[l])>abs(nums[r]):
                final.append(nums[l]**2)
                l+=1
            else:
                final.append(nums[r]**2)
                r-=1
        final.reverse()
        return final
