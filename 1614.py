# https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/
class Solution:
    def maxDepth(self, s: str) -> int:
        stack = []
        ans = 0
        for i in s:
            if stack and i == ")":
                stack.pop()
            elif i == "(":
                stack.append(i)
                ans = max(ans, len(stack))
        return ans


print(Solution().maxDepth("(1)+((2))+(((3)))"))
