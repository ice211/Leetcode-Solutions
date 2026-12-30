class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set_nums = set(nums)
        max_count = 0
        
        for each in set_nums:
            if each - 1 not in set_nums:
                head = each
                count = 1

                while head + 1 in set_nums:
                    count += 1 
                    head += 1 
            
                max_count = max(count, max_count)

        return max_count
            
            



    

   