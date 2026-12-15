# Last updated: 12/15/2026, 9:07:59 AM
1class Solution(object):
2    def countPrefixes(self, words, s):
3        """
4        :type words: List[str]
5        :type s: str
6        :rtype: int
7        """
8        count=0
9        for i in words:
10            if i in s and s.index(i)==0:
11                count+=1
12        return count
13        