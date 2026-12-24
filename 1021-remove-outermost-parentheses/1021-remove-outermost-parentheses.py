class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack = []
        result = []

        for each in s:
            if stack:
                if each == "(":
                    result.append(each)
                    stack.append(each)
                else:
                    stack.pop()

                    if stack:
                        result.append(")")

            else:
                    stack.append(each)
        return "".join(result)