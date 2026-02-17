# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool:
    if version >= 4:
        return True
    return False


# https://leetcode.com/problems/first-bad-version/description/
class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n
        while l <= r:
            mid = (l + r) // 2
            if isBadVersion(mid):
                r = mid - 1
            else:
                l = mid + 1
        return l
