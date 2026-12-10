# Last updated: 12/10/2026, 9:51:21 AM
1class Solution(object):
2    def canConstruct(self, a, b):
3        c={}
4        if len(a)>len(b):
5            return False
6        for i in b:
7            if i in c:
8                c[i]+=1
9            else:
10                c[i]=1
11        for i in a:
12            if i not in c:
13                return False
14            if c[i]==0:
15                return False
16            c[i]-=1
17        return True
18