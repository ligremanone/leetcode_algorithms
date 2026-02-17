from typing import List


# https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/description/
class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        sum_of_nums = 0
        sum_of_digits = 0
        for i in nums:
            sum_of_nums += i
            while i > 9:
                i, d = divmod(i, 10)
                sum_of_digits += d
            sum_of_digits += i
        return abs(sum_of_nums - sum_of_digits)
