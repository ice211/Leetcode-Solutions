class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        checkable = path.split('/')

        for each in checkable:
            if each == '.' or each == '':
                continue
            if each =='..':
                if stack:
                    stack.pop()
                
            else:
                stack.append(each)
        return "/" + "/".join(stack)