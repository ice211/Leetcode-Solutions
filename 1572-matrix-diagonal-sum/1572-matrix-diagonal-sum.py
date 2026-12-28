class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        leftSum, rightSum = 0, 0 
        initialSum= 0

        for i in range(len(mat)):
            leftSum += mat[i][i]
            rightSum += mat[i][len(mat)-1-i]

        initialSum = leftSum+rightSum

        if len(mat) % 2 == 1:
            center = mat[len(mat) // 2][len(mat)//2]
            initialSum = initialSum - center
        return initialSum

