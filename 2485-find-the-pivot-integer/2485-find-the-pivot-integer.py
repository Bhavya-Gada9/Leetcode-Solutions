class Solution(object):
    def pivotInteger(self, n):
        """
        :type n: int
        :rtype: int
        """
        total = n*(n+1)//2
        left = 0
        for x in range(1,n+1):
            left  = left + x
            right = total - left + x
            if left == right:
                return x
        return -1
        