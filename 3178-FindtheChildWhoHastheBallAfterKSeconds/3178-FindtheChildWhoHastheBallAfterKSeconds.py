# Last updated: 12/10/2026, 11:32:48 AM
1class Solution(object):
2    def numberOfChild(self, n, k):
3        n-=1
4        r=k/n
5        rem=k%n
6        if(r%2==0):
7            return rem
8        else:
9            return n-rem
10
11        