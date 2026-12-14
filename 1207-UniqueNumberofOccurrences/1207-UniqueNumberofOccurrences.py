# Last updated: 12/14/2026, 9:12:23 AM
1class Solution(object):
2    def uniqueOccurrences(self, arr):
3        """
4        :type arr: List[int]
5        :rtype: bool
6        """
7        b={}
8        for i in arr:
9            b[i]=b.get(i,0)+1
10        c=[]
11        for i in b:
12            if b[i] in c:
13                return False
14            c.append(b[i])
15        return True
16