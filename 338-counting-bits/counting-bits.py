class Solution:
    def countBits(self, n: int) -> list[int]:
        if n==0:
            return [0]
        ans=[0]
        for i in range(1,n+1):
            
            y=i//2
            sum=ans[y]
            if i%2!=0:
                sum+=1
            ans.append(sum)
        return ans