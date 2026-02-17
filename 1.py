from collections import Counter
from typing import List


# https://leetcode.com/problems/two-sum/description/
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        db = {}
        for i, num in enumerate(nums):
            pair = target - num
            if pair in db:
                return [db[pair], i]
            db[num] = i
