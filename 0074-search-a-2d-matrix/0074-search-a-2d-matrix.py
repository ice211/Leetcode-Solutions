class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        totalRows = len(matrix)
        totalCols = len(matrix[0])

        l = 0
        r = totalRows * totalCols - 1 
        
        while l<=r:
            mid = (l + r)//2
            checkRow = mid//totalCols
            checkCol = mid%totalCols

            if matrix[checkRow][checkCol] == target:
                return True
            elif matrix[checkRow][checkCol] > target:
                r = mid - 1 
            else:
                l = mid + 1 
        return False

