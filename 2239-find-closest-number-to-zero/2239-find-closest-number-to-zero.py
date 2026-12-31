class Solution(object):
    def findClosestNumber(self, nums):
        close = []
        for n in nums:
            close.append((abs(n), -n))
        return -min(close)[1]