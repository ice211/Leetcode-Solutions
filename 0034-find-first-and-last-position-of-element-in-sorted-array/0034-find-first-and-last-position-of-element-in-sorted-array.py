class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def leftSweep(l,r):
            idx = -1
            while l <= r:
                mid = (l+r)//2
                if nums[mid] == target:
                    idx = mid
                    r = mid-1
                elif target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            return idx

        def rightSweep(l,r):
            idx = -1
            while l <= r:
                mid = (l+r)//2
                if nums[mid] == target:
                    idx = mid
                    l = mid+1
                elif target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            return idx

        n = len(nums)
        l = 0
        r = n - 1
        while l<=r:
            m = (l + r)//2
            if nums[m] == target:
                leftInd = leftSweep(0,m)
                rightInd = rightSweep(m,r)
                return[leftInd, rightInd]

            elif nums[m] > target:
                r = m - 1
            else:
                l = m + 1 
        return [-1,-1]
        