# Last updated: 12/15/2026, 6:38:03 PM
1class Solution(object):
2    def findDisappearedNumbers(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: List[int]
6        """
7        c=[]
8        s=set(nums)
9        for i in range(1,len(nums)+1):
10            if i not in s:
11                c.append(i)
12        return c