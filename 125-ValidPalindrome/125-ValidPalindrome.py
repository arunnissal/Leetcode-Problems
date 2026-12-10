# Last updated: 12/10/2026, 9:19:31 AM
1class Solution(object):
2    def isPalindrome(self, s):
3        i,j=0,len(s)-1
4        while(i<=j):
5            if(not s[i].isalnum()):
6                i+=1
7            elif(not s[j].isalnum()):
8                j-=1
9            else:
10                if(s[i].lower()!=s[j].lower()):
11                    return False
12                i+=1
13                j-=1
14        return True
15        