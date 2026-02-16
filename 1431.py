from typing import List


# https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/description/
class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        max_candy = max(candies)
        return [i + extraCandies >= max_candy for i in candies]
