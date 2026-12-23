class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        r = 0
        count = 0
        mini = k

        while r < len(blocks):
            while r - l + 1 <= k:
                if blocks[r] == "W":
                    count += 1
                r += 1

            mini = min(mini, count)

            if blocks[l] == "W":
                count -= 1
                
            l+= 1
        return mini


