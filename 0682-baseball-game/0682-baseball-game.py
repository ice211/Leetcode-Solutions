class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []

        for each in operations:
            if stack and each == "C":
                stack.pop()
            elif stack and each == "D":
                stack.append(2*stack[-1])
            elif stack and each == "+":
                stack.append(stack[-1] + stack[-2])
            else:
                stack.append(int(each))
        return sum(stack)

        
        