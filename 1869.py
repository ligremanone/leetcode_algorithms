# https://leetcode.com/problems/longer-contiguous-segments-of-ones-than-zeros/description/
class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        return max(map(lambda x: len(x), s.split("0"))) > max(
            map(lambda x: len(x), s.split("1"))
        )
