from collections import Counter
from typing import List


# https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/description/
class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        chars_counter = Counter(chars)
        return sum(len(word) for word in words if Counter(word) <= chars_counter)
