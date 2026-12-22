class Solution(object):
    def repeatedStringMatch(self, a, b):
        s = a
        count = 1

        while len(s) < len(b):
            s = s + a
            count += 1

        if b in s:
            return count

        if b in s + a:
            return count + 1

        return -1