class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        number, summ = 0,0
        l,r = 0, 0 
        n = len(arr)
        average = float("-inf")

        while r<n:
            while r - l + 1 <= k:
                summ += arr[r]
                r += 1 
            
            average = summ / k

            if average >= threshold:
                number += 1 
            summ = summ - arr[l]
            l += 1 
        return number 
