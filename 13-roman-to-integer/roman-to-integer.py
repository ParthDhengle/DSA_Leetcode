class Solution:
    def romanToInt(self, s: str) -> int:
        ans=0
        n=len(s)
        for i in range(n-1,-1,-1):
            c=s[i]
            if c=='I':
                if i<n-1 and (s[i+1]=='V' or s[i+1]=='X'):
                    ans-=1
                else:
                    ans+=1
            if c=='V':
                ans+=5
            if c=='X':
                if i<n-1 and (s[i+1]=='L' or s[i+1]=='C'):
                    ans-=10
                else:
                    ans+=10
            if c=="L":
                ans+=50
            if c=='C':
                if i<n-1 and (s[i+1]=='D' or s[i+1]=="M"):
                    ans-=100
                else:
                    ans+=100
            if c=="D":
                ans+=500
            if c=="M":
                ans+=1000
        return ans
            
