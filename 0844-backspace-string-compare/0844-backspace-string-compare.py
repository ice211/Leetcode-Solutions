class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:

        stackS = []
        stackT = []

        for each in s:
            if not stackS and each == "#":
                continue
            elif stackS and each == "#":
                stackS.pop()
            else:
                stackS.append(each)
        
        for each in t:
            if not stackT and each == "#":
                continue
            elif stackT and each == "#":
                stackT.pop()
            else:
                stackT.append(each)
        
        return stackS == stackT
            
        