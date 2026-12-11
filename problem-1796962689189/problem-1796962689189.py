# Last updated: 12/11/2026, 9:48:09 AM
1class Solution(object):
2    def maxRepeating(self, sequence, word):
3        """
4        :type sequence: str
5        :type word: str
6        :rtype: int
7        """
8        i=1
9        while word*i in sequence:
10            i+=1
11        return i-1