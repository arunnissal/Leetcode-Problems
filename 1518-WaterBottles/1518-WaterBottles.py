# Last updated: 12/11/2026, 2:07:03 PM
1class Solution(object):
2    def numWaterBottles(self, numBottles, numExchange):
3        """
4        :type numBottles: int
5        :type numExchange: int
6        :rtype: int
7        """
8        initial=numBottles
9        while (numBottles>=numExchange):
10            new = numBottles//numExchange
11            balance=numBottles%numExchange
12            initial+=new
13            numBottles=new+balance
14        return initial