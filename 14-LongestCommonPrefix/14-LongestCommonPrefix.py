# Last updated: 12/10/2026, 9:58:07 AM
1class Solution:
2    def longestCommonPrefix(self, strs):
3        strs.sort()
4        s = ""
5        i = 0
6        length = len(strs)
7        while i < len(strs[0]):
8            if strs[0][i] == strs[length - 1][i]:
9                s += strs[0][i]
10            else:
11                break
12            i += 1
13        return s