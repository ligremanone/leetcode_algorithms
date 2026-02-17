# https://leetcode.com/problems/circular-sentence/
class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        if sentence[0] != sentence[-1]:
            return False
        lst = sentence.split()
        for i in range(len(lst) - 1):
            if lst[i][-1] != lst[i + 1][0]:
                return False
        return True
