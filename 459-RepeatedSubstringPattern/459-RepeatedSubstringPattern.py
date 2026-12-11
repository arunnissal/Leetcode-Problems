# Last updated: 12/11/2026, 9:34:13 AM
1class Solution(object):
2    def repeatedSubstringPattern(self, s):
3        c=s+s
4        temp=c[1:len(c)-1]
5        return (s in temp)