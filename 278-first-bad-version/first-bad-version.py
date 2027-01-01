# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        ans = 0
        first = 0
        last = n
        while first<=last:
            mid = (first+last)//2
            if isBadVersion(mid):
                ans = mid
                last = mid - 1
                
            else:
                first = mid+1
        return ans