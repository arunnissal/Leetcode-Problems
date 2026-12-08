# Last updated: 12/8/2026, 1:55:58 PM
1class Solution(object):
2    def findMaxConsecutiveOnes(self, nums):
3        l=len(nums)
4        m=0
5        c=0
6        i=0
7        while(i<l):
8            if(nums[i]==1):
9                c+=1
10                m=max(c,m)
11            else:
12                c=0
13            i+=1
14        return m
15        