class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        row = len(mat)
        cols = len(mat[0])

        count = 0
        best_idx = 0

        for i in range(row):
            freq = 0
            for j in range(cols):
                if mat[i][j] == 1:
                    freq +=1
            if freq > count:
                count = freq
                best_idx = i

        return [best_idx,count]

        