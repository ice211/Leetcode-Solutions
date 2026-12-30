class Solution:
    def removeDuplicates(self, s: str) -> str:
        # abbaca []

        stack = []

        for each in s:
            if stack and each == stack[-1]:
                stack.pop()
              
            else:
                stack.append(each)
        return "".join(stack) 