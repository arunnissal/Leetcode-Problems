# Last updated: 12/9/2026, 9:58:20 AM
1class Solution(object):
2    def largestAltitude(self, gain):
3        gain.insert(0,0)
4        n=len(gain)
5        
6        for i in range(1,n):
7            gain[i]+=gain[i-1]
8        return max(gain)
9
10        