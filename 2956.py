from typing import List


# https://leetcode.com/problems/find-common-elements-between-two-arrays/description/
class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1_set = set(nums1)
        nums2_set = set(nums2)
        ans1, ans2 = 0, 0
        for i in nums1:
            if i in nums2_set:
                ans1 += 1
        for i in nums2:
            if i in nums1_set:
                ans2 += 1
        return [ans1, ans2]
