from typing import List


# https://leetcode.com/problems/row-with-maximum-ones/description/
class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        max_row = 0
        max_count = 0
        for i, row in enumerate(mat):
            if sum(row) > max_count:
                max_count = sum(row)
                max_row = i
        return [max_row, max_count]
