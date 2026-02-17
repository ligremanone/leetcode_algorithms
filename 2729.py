# https://leetcode.com/problems/check-if-the-number-is-fascinating/description/
class Solution:
    def isFascinating(self, n: int) -> bool:
        res = f"{n}{n*2}{n*3}"
        return len(res) == 9 and set(res) == set("123456789")
