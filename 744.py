from typing import List


# https://leetcode.com/problems/find-smallest-letter-greater-than-target/description/
class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        left, r = 0, len(letters) - 1
        while left <= r:
            mid = (left + r) // 2
            if letters[mid] > target:
                r = mid - 1
            else:
                left = mid + 1
        return letters[left % len(letters)]
