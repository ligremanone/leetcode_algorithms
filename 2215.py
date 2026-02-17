from typing import List


# https://leetcode.com/problems/find-the-difference-of-two-arrays/description/
class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        return [list(set(nums1) - set(nums2)), list(set(nums2) - set(nums1))]
