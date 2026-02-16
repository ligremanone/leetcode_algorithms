from typing import List


# https://leetcode.com/problems/shuffle-string/description/
class Solution:
    def restoreString(self, s: str, indices: List[int]) -> str:
        ans = [""] * len(s)
        for i, d in enumerate(s):
            ans[indices[i]] = d
        return "".join(ans)
