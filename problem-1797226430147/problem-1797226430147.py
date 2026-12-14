# Last updated: 12/14/2026, 11:03:50 AM
1class Solution(object):
2    def checkIfExist(self, arr):
3        """
4        :type arr: List[int]
5        :rtype: bool
6        """
7        a=len(arr)
8        for i in range(a):
9            for j in range(i+1,a):
10                if arr[i]==2*arr[j] or 2*arr[i]==arr[j]:
11                    return True
12        return False