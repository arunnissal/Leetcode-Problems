# Last updated: 12/11/2026, 2:46:45 PM
1class Solution(object):
2    def convertToBase7(self, num):
3        temp=abs(num)
4        c=""
5        while (temp>=7):
6            rem=temp%7
7            temp=temp//7
8            c+=str(rem)
9        c+=str(temp)
10        if(num<0):
11            c+='-'
12        return ''.join(c[::-1])