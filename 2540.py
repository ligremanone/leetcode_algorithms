from typing import List


# https://leetcode.com/problems/minimum-common-value/description/
class Solution:
    def getCommon(self, nums1: List[int], nums2: List[int]) -> int:
        pointer_num1, pointer_num2 = 0, 0
        while pointer_num1 < len(nums1) and pointer_num2 < len(nums2):
            if nums1[pointer_num1] == nums2[pointer_num2]:
                return nums1[pointer_num1]
            elif nums1[pointer_num1] < nums2[pointer_num2]:
                pointer_num1 += 1
            else:
                pointer_num2 += 1
        return -1
