# Last updated: 12/10/2026, 9:13:53 AM
1class Solution(object):
2    def isPalindrome(self, s):
3        c=""
4        for i in s:
5            if i.isalnum():
6                c+=i
7        c=''.join(c.lower())
8        d=c[::-1]
9        return c==d
10        