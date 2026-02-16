from typing import List


# https://leetcode.com/problems/summary-ranges/description/
class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        nums.append(float("inf"))
        ans = []
        start = nums[0]
        for i in range(1, len(nums)):
            if nums[i] - nums[i - 1] != 1:
                end = nums[i - 1]
                if start == end:
                    ans.append(str(start))
                else:
                    ans.append(str(start) + "->" + str(end))
                start = nums[i]
        print(start)
        return ans
