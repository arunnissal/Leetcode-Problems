# Last updated: 12/15/2026, 6:13:18 PM
1class Solution(object):
2    def findMaxConsecutiveOnes(self, nums):
3        l=len(nums)
4        c,m=0,0
5        for i in range(l):
6            if nums[i]==1:
7                c+=1
8            else:
9                # print(c)
10                if(m<=c):
11                    m=c
12                c=0
13        if nums[l-1]==1 and c>m:
14            m=c
15        return m