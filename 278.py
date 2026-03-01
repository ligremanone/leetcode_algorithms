# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool:
    if version >= 4:
        return True
    return False


# https://leetcode.com/problems/first-bad-version/description/
class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left <= right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid - 1
            else:
                left = mid + 1
        return left
