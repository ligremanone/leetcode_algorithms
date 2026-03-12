class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def typing(s: str) -> list[str]:
            stack: list[str] = []
            for i in s:
                if stack and i == "#":
                    stack.pop()
                elif i != "#":
                    stack.append(i)
            return stack

        return typing(s) == typing(t)


print(Solution().backspaceCompare("y#fo##f", "y#f#o##f"))
