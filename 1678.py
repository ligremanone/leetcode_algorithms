# class Solution:
#     def interpret(self, command: str) -> str:
#         return command.replace("()", "o").replace("(al)", "al")


# https://leetcode.com/problems/goal-parser-interpretation/description/
class Solution:
    def interpret(self, command: str) -> str:
        ans = ""
        tmp = ""
        for i in command:
            tmp += i
            if tmp == "G":
                ans += "G"
                tmp = ""
            elif tmp == "()":
                ans += "o"
                tmp = ""
            elif tmp == "(al)":
                ans += "al"
                tmp = ""
        return ans
