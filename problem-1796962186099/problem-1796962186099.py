# Last updated: 12/11/2026, 9:39:46 AM
1class Solution(object):
2    def rotateString(self, s, goal):
3        l=len(s)
4        m=len(goal)
5        if(l!=m):
6            return False
7        return goal in s+s
8        