class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for each in asteroids:
            alive = True
            
            while stack and stack[-1] > 0 and each < 0:
                if abs(stack[-1]) < abs(each):
                    stack.pop()
                    continue
                    
                elif abs(stack[-1]) > abs(each):
                    alive = False
                    break
                else:
                    stack.pop()
                    alive = False
                    break
                    
            if alive == True:
                stack.append(each)
        return stack