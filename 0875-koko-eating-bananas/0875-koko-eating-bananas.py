class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1
        r = max(piles)
        result = r

        while l<= r:
            m = (l+r)//2
            hours = 0 

            for each in piles:
                hours += math.ceil(each/m)

            if hours <= h:
                result = m
                r = m - 1 
            else:
                l = m + 1
        return result
