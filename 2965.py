from typing import List


# https://leetcode.com/problems/find-missing-and-repeated-values/description/
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        ans1 = 0
        repeated = set()
        flat_list = [num for row in grid for num in row]
        for num in flat_list:
            if num in repeated:
                ans1 = num
                break
            else:
                repeated.add(num)
        ans2 = set(i for i in range(1, len(grid) ** 2 + 1)) - set(flat_list)
        return [ans1, ans2.pop()]
