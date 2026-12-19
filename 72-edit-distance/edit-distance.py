class Solution:
    def rec(self, w1, w2,i,j,dp):
        if i==len(w1):
            return len(w2)-j
        if j==len(w2):
            return len(w1)-i
        if dp[i][j]!=-1:
            return dp[i][j]
        if w1[i]==w2[j]:
            return self.rec(w1,w2,i+1,j+1,dp)
        replace=1+self.rec(w1,w2,i+1,j+1,dp)
        delete=1+self.rec(w1,w2,i+1,j,dp)
        insert=1+self.rec(w1,w2,i,j+1,dp)
        dp[i][j]=min(replace, delete, insert)
        return dp[i][j]
    def minDistance(self, word1: str, word2: str) -> int:
        m=len(word1)
        n=len(word2)
        dp=[[-1]*n for _ in range(m)]
        return self.rec(word1,word2,0,0,dp)