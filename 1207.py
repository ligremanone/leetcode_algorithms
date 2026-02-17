from collections import Counter
from typing import List


# https://leetcode.com/problems/unique-number-of-occurrences/description/
class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        arr_counter = Counter(arr)
        return len(arr_counter) == len(set(arr_counter.values()))
