from typing import List


# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        while numbers[left] + numbers[right] != target:
            pair_sum = numbers[left] + numbers[right]
            if pair_sum > target:
                right -= 1
            else:
                left += 1
        return [left + 1, right + 1]
