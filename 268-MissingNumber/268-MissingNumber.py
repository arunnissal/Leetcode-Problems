# Last updated: 12/15/2026, 6:49:22 PM
1class Solution(object):
2    def missingNumber(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: int
6        """
7        a=set(nums)
8        l=len(nums)+1
9        for i in range(l):
10            if i not in a:
11                return i
12        return -1