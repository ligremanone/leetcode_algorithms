# https://leetcode.com/problems/path-crossing/description/
class Solution:
    def isPathCrossing(self, path: str) -> bool:
        x, y = 0, 0
        visited = {(x, y)}
        for i in path:
            dx, dy = 0, 0
            if i == "N":
                dx, dy = 0, 1
            elif i == "E":
                dx, dy = 1, 0
            elif i == "S":
                dx, dy = 0, -1
            elif i == "W":
                dx, dy = -1, 0
            x += dx
            y += dy
            if (x, y) in visited:
                return True
            visited.add((x, y))
        return False
