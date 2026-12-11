# Last updated: 12/11/2026, 11:31:32 AM
1class Solution(object):
2    def romanToInt(self, s):
3        a={"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
4        ans=0
5        for i in range(len(s)):
6            if i<len(s)-1 and a[s[i]]<a[s[i+1]]:
7                ans-=a[s[i]]
8            else:
9                ans+=a[s[i]]
10        return ans        