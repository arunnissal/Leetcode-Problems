# Last updated: 12/10/2026, 9:38:44 AM
1class Solution(object):
2    def firstUniqChar(self, s):
3        a={}
4        for i in s:
5            if i in a:
6                a[i]+=1
7            else:
8                a[i]=1
9        l=len(s)
10        for i in range(l):
11            if a[s[i]]==1:
12                return i
13        return -1
14