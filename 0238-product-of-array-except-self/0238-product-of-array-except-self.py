class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        store = []
        for i in range(len(nums)):
            