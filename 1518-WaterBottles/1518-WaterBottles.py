# Last updated: 12/10/2026, 2:14:58 PM
1class Solution(object):
2    def numWaterBottles(self, numBottles, numExchange):
3        initial=numBottles
4        while(numBottles>=numExchange):
5            r=numBottles//numExchange
6            l=numBottles%numExchange
7            initial+=r
8            numBottles=r+l
9        return initial
10        