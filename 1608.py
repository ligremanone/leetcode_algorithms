from typing import List


# https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/description/
class Solution:
    def specialArray(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        l, r = 0, n - 1
        while l <= r:
            mid = (l + r) // 2
            x = n - mid
            if nums[mid] >= x:
                r = mid - 1
            else:
                l = mid + 1
        if l < n:
            x = n - l
            if l == 0 or nums[l - 1] < x:
                return x
        return -1
