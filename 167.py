from typing import List


# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        while numbers[l] + numbers[r] != target:
            pair_sum = numbers[l] + numbers[r]
            if pair_sum > target:
                r -= 1
            else:
                l += 1
        return [l + 1, r + 1]
