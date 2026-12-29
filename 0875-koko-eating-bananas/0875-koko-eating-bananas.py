class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1
        r = max(piles)
        result = 0

        while l <= r:
            mid = (l+r)//2
            hours = 0

            for each in piles:
                hours += math.ceil(each/mid)
            
            if hours > h:
                l = mid + 1 
            else:
                result = mid
                r = mid - 1 
        return result
            




