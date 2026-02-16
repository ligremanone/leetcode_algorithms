from typing import List


# https://leetcode.com/problems/matrix-diagonal-sum/description/
class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        n = len(mat)
        col1 = 0
        col2 = n - 1
        ans = 0
        for row in range(n):
            ans += mat[row][col1]
            if row != col2:
                ans += mat[row][col2]
            col1 += 1
            col2 -= 1
        return ans
