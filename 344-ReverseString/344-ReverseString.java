// Last updated: 12/10/2026, 9:06:32 AM
1class Solution {
2    public void reverseString(char[] s) {
3        int i=0,j=s.length-1;
4        while(i<j){
5            char temp=s[j];
6            s[j]=s[i];
7            s[i]=temp;
8            i++;
9            j--;
10        }
11        
12    }
13}