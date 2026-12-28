class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack, result = [], []

        for each in s:
            if not stack:
                stack.append(each)

            elif stack:
                if each == "(":
                    stack.append(each)
                    result.append(each)
                else:
                    stack.pop()
                    if stack:
                        result.append(each)
        return "".join(result)  