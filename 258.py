# https://leetcode.com/problems/add-digits/description/
class Solution:
    def addDigits(self, num: int) -> int:
        while num > 9:
            new_num = 0
            tmp = num
            while tmp:
                tmp, d = divmod(tmp, 10)
                new_num += d
            num = new_num
        return num
