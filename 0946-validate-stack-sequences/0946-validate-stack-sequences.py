class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        stack = []
        pop_num_index = 0

        for each in pushed:
            stack.append(each)
            while stack and pop_num_index < len(popped) and stack[-1] == popped[pop_num_index]: 
                    stack.pop()
                    pop_num_index += 1
        
        if not stack:
            return True
        return False