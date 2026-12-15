# Last updated: 12/15/2026, 9:04:19 AM
1class Solution(object):
2    def isPrefixOfWord(self, sentence, searchWord):
3        a=list(sentence.split(' '))
4        for i in a:
5            if searchWord in i and i.index(searchWord)==0:
6                return a.index(i)+1
7        return -1
8        