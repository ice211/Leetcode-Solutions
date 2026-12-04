class Solution:
    def search(self, nums: list[int], target: int) -> int:
       #start by finding the minimum in the array. This will divide the left and right half which can be used to find the target.
        n = len(nums)
        l = 0 
        r = n - 1 

        while l < r:
            mid = (l+r)//2 

            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1 
        minIndex = l

        if minIndex == 0:
            l,r = 0, n-1
        elif target >= nums[0] and target <= nums[minIndex-1]:
            l,r = 0,minIndex - 1 
        else:
            l, r = minIndex, n-1

        while l <= r:
            mid = (l+r)//2 
            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                l = mid + 1
            else:
                r = mid - 1 
        return -1 
        