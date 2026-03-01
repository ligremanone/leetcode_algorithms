from typing import List


# https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/description/
class Solution:
    def specialArray(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        left, right = 0, n - 1
        while left <= right:
            mid = (left + right) // 2
            x = n - mid
            if nums[mid] >= x:
                right = mid - 1
            else:
                left = mid + 1
        if left < n:
            x = n - left
            if left == 0 or nums[left - 1] < x:
                return x
        return -1
