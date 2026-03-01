# https://leetcode.com/problems/palindrome-number/description/
class Solution:
    def __init__(self):
        self.ans = ""

    def update_ans(self, left: int, right: int, text: str):
        while left >= 0 and right < len(text) and text[left] == text[right]:
            if right - left + 1 > len(self.ans):
                self.ans = text[left : right + 1]
            left -= 1
            right += 1

    def longestPalindrome(self, text: str) -> str:
        for i in range(len(text)):
            self.update_ans(i, i, text)
            self.update_ans(i, i + 1, text)
        return self.ans
