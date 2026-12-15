# Last updated: 12/15/2026, 9:06:12 AM
1class Solution(object):
2    def prefixCount(self, words, pref):
3        """
4        :type words: List[str]
5        :type pref: str
6        :rtype: int
7        """
8        count=0
9        for i in words:
10            if pref in i and i.index(pref)==0:
11                count+=1
12        return count