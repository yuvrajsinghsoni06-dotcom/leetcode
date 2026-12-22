class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n= len(mat)

        total = 0
        for i in range(n):
            total += mat[i][i]  #primary diagonal
            total += mat[i][n-1-i]  # secondary

        if n % 2 == 1:
            total -= mat[n//2][n//2]
        
        return total
        