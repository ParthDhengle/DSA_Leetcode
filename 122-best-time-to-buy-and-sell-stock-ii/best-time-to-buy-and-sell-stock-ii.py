class Solution:
    def rec(self, prices, prev,i,dp):
        if i==len(prices):
            return 0
        if dp[prev][i]!=-1:
            return dp[prev][i]
        if prev==1:
            sell=prices[i]+ self.rec(prices, 0, i+1,dp)
            skip=self.rec(prices, 1, i+1,dp)
            dp[prev][i]=max(sell,skip)
            return dp[prev][i]
        
        buy= -prices[i] + self.rec(prices,1,i+1,dp)
        skip=self.rec(prices,0,i+1,dp)
        dp[prev][i]=max(buy,skip)
        return dp[prev][i]
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        dp=[[-1]*n for _ in range(2)]
        return self.rec(prices,0,0,dp)