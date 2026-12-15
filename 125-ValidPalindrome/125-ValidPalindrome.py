# Last updated: 12/15/2026, 12:29:41 PM
1class Solution(object):
2    def isPalindrome(self, s):
3        if s is None:
4            return False
5        cleaned="".join(ch.lower() for ch in s if ch.isalnum())
6        return cleaned==cleaned[::-1]
7        