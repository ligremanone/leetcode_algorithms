# class Solution:
#     def truncateSentence(self, s: str, k: int) -> str:
#         return " ".join(s.split()[:k])


# https://leetcode.com/problems/truncate-sentence/description/
class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        spaces = 0
        for i, character in enumerate(s):
            if character == " ":
                spaces += 1
            if spaces == k:
                return s[:i]
        return s
