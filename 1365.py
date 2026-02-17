from collections import Counter
from typing import List


# https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/description/
class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        ans = []
        sorted_nums = sorted(nums)
        db = {}
        for i, num in enumerate(sorted_nums):
            if num not in db:
                db[num] = i
        for num in nums:
            ans.append(db[num])
        return ans
