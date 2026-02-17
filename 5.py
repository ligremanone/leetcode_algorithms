# https://leetcode.com/problems/palindrome-number/description/
class Solution:
    def __init__(self):
        self.ans = ""

    def update_ans(self, l: int, r: int, s: str):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if r - l + 1 > len(self.ans):
                self.ans = s[l : r + 1]
            l -= 1
            r += 1

    def longestPalindrome(self, s: str) -> str:
        for i in range(len(s)):
            self.update_ans(i, i, s)
            self.update_ans(i, i + 1, s)
        return self.ans
