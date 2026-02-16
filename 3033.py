from typing import List


# https://leetcode.com/problems/modify-the-matrix/description/
class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == -1:
                    maxx = 0
                    for k in range(rows):
                        if matrix[k][j] > maxx:
                            maxx = matrix[k][j]
                    matrix[i][j] = maxx
        return matrix
