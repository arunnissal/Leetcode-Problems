# Last updated: 12/10/2026, 9:22:59 AM
1class Solution(object):
2    def isAnagram(self, s, t):
3        return sorted(s)==sorted(t)        