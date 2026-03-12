# https://leetcode.com/problems/make-the-string-great/
class Solution:
    def makeGood(self, s: str) -> str:
        stack = []
        for i in s:
            if stack and stack[-1] == i.swapcase():
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)


print(Solution().makeGood("abBAcC"))
