class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        #W B B W W B B W B W
        #      L
        #                  R
        #count = 3
        l,r = 0,0
        count = 0
        min_count = float('inf')

        while r<len(blocks):
            while r - l + 1 <= k:
                if blocks[r] == 'W':
                    count += 1
                    r += 1  

                else:
                    r += 1
                    continue
            
            min_count = min(min_count, count)
            
            if blocks[l] == 'W':
                count -= 1 
            l += 1
        return min_count 

