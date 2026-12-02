# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        r = n 

        while l < r:
            mid = (l + r)//2
            if isBadVersion(mid):
                r = mid
            else:
                l = mid + 1

        return l
        
# Time Complexity: O(log n) - Binary search eliminates half of the remaining versions in each iteration.
# Space Complexity: O(1) - Only uses three variables (l, r, mid), regardless of input size.