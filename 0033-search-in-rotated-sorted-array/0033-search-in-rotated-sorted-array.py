class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1 

        while l < r:
            mid = (l + r)//2
            if nums[mid] > nums[r]:
                l = mid + 1 
            else:
                r = mid 
        minIndex = l 
    
        if minIndex == 0:
            l,r = 0, n-1
        elif target >= nums[0] and target <= nums[minIndex-1]:
            l, r = 0, minIndex - 1 
        else:
            l, r = minIndex, n - 1
        
        while l<= r:
            mid = (l + r)//2
            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                l = mid + 1 
            else:
                r = mid - 1 
        
        return -1 

