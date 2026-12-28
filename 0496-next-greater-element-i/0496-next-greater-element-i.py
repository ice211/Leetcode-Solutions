class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack, result = [],[]
        hMap = {}

        for each in reversed(nums2):
            while stack and stack[-1] < each:
                stack.pop()
            
            if not stack:
                hMap[each] = -1 
            else:
                hMap[each] = stack[-1]
        
            stack.append(each)
        
        for each in nums1:
            result.append(hMap[each])
        return result