# https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/description/
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        prod = 1
        summ = 0
        while n:
            n, d = divmod(n, 10)
            prod *= d
            summ += d
        return prod - summ
