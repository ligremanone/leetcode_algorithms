from typing import List


# https://leetcode.com/problems/transpose-matrix/description/
class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        rows = len(matrix)
        cols = len(matrix[0])
        ans = []
        for i in range(cols):
            new_rows = []
            for j in range(rows):
                new_rows.append(matrix[j][i])
            ans.append(new_rows)
        return ans
