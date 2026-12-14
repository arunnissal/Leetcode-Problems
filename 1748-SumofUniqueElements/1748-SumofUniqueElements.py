# Last updated: 12/14/2026, 1:57:19 PM
1class Solution(object):
2    def sumOfUnique(self, nums):
3        d={}
4        for i in nums:
5            d[i]=d.get(i,0)+1
6        s=0
7        for i in d:
8            if d[i]==1:
9                s+=i
10
11        return s