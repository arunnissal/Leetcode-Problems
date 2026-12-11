# Last updated: 12/11/2026, 3:01:31 PM
1class Solution(object):
2    def maxBottlesDrunk(self, numBottles, numExchange):
3        """
4        :type numBottles: int
5        :type numExchange: int
6        :rtype: int
7        """
8        initial=numBottles
9        while(numBottles>=numExchange):
10            numBottles-=numExchange
11            initial+=1
12            numExchange+=1
13            numBottles+=1
14        return initial