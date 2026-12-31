class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        lst = []
        for word in s.split():
            lst.append(word)
        length = len(lst[-1])
        return length
        