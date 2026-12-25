class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack, result = [], []
        next_greater = {}

        for each in reversed(nums2): 
            while stack and stack[-1] < each: #2,3
                stack.pop() #3,1,2
                
            if not stack: 
                next_greater[each] = -1
            else:
                next_greater[each] = stack[-1]

            stack.append(each) #1
           
        for each in nums1:
            value = next_greater[each]
            result.append(value)
        
        return result