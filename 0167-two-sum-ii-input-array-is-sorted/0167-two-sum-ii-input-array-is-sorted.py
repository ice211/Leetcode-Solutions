class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        #result = []
        l ,r = 0, len(numbers)-1

        while l<r: # loop until l and r meet at a place 
            needed = target - numbers[l]
            if needed > numbers[r]: # if r is smaller, there is no number so we need to change the l
                l += 1
            elif needed < numbers[r]: #if we need a smaller number we move r one step
                r -= 1
            if numbers[r] == needed:
                return [l+1,r+1]