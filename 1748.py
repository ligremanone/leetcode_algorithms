from typing import List
from collections import Counter


# https://leetcode.com/problems/sum-of-unique-elements/description/
class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        counter = Counter(nums)
        ans = 0
        for num, count in counter.items():
            if count == 1:
                ans += num
        return ans
