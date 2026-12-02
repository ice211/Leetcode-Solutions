class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        def rightSweep(l,r):
            endingPosition = -1 
            while l <= r:
                mid = (l+r)//2
                if nums[mid] == target:
                    endingPosition = mid
                    l = mid + 1
                else:
                    r = mid - 1
            return endingPosition

        def leftSweep(l,r):
            startingPosition = -1 
            while l <= r:
                mid = (l+r)//2
                if nums[mid] == target:
                    startingPosition = mid
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return startingPosition

        n = len(nums)
        l = 0
        r = n -1
        savedIndex = -1  

        while l <= r:
            mid = (l +r)//2
            if nums[mid] == target:
                savedIndex = mid
                rightIndex = rightSweep(savedIndex, r)
                leftIndex = leftSweep(0, savedIndex)
                return (leftIndex, rightIndex) 
            elif nums[mid] < target:
                l = mid + 1 
            else:
                r = mid - 1
        return [-1,-1]

