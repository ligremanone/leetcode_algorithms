# https://leetcode.com/problems/next-greater-element-i/
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        greater_dict = {}
        stack = []
        ans = []
        for i in nums2:
            while stack and i > stack[-1]:
                greater_dict[stack.pop()] = i
            stack.append(i)
        for i in nums1:
            if i in greater_dict:
                ans.append(greater_dict[i])
            else:
                ans.append(-1)
        return ans


print(Solution().nextGreaterElement([2, 4], [1, 2, 1, 4]))
