# https://leetcode.com/problems/minimum-string-length-after-removing-substrings/
class Solution:
    def minLength(self, s: str) -> int:
        stack = []
        pairs = {"B": "A", "D": "C"}
        for i in s:
            if stack and i in pairs and pairs[i] == stack[-1]:
                stack.pop()
            else:
                stack.append(i)
        return len(stack)


print(Solution().minLength("ACBBD"))
