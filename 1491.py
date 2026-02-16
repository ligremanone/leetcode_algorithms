from typing import List


# https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/description/
class Solution:
    def average(self, salary: List[int]) -> float:
        summ = 0
        lenn = 0
        minn = salary[0]
        maxx = salary[0]
        for i in salary:
            summ += i
            lenn += 1
            if i < minn:
                minn = i
            if i > maxx:
                maxx = i
        return (summ - minn - maxx) / (lenn - 2)
