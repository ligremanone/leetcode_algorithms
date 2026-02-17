from typing import List


# https://leetcode.com/problems/apple-redistribution-into-boxes/description/
class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        ans = 0
        total_apples = sum(apple)
        capacity.sort(reverse=True)
        for i in capacity:
            total_apples -= i
            ans += 1
            if total_apples <= 0:
                break
        return ans
