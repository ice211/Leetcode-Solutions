class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1 
        most_water = 0

        while l < r:
            distance = r - l
            valid_height = min(height[l], height[r])
            water_amount = distance * valid_height 
            most_water = max(water_amount, most_water)

            if height[l] < height[r]:
                l += 1
            elif height[r] < height[l]:
                r -= 1 
            else:
                l += 1
        return most_water 


