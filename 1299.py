from typing import List


# https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/description/
class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxx = -1
        for i in range(len(arr) - 1, -1, -1):
            temp = arr[i]
            arr[i] = maxx
            if temp > maxx:
                maxx = temp
        return arr
