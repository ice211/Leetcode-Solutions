class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        total_integers = rows * cols

        l = 0
        r = total_integers - 1 

        while l<=r:
            mid = (l+r)//2

            target_row = mid // cols 
            target_col = mid % cols
            
            if matrix[target_row][target_col] == target:
                return True
            elif matrix[target_row][target_col] < target:
                l = mid + 1
            else:
                r = mid - 1 
        return False