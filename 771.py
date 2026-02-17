# https://leetcode.com/problems/jewels-and-stones/description/
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewels_set = set(jewels)
        ans = 0
        for i in stones:
            if i in jewels_set:
                ans += 1
        return ans
