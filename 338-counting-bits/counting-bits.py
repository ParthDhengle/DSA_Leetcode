class Solution:
    def countBits(self, n: int) -> list[int]:
        ans=[]
        for i in range(n+1):
            sum=0
            while i!=0:
                sum+=i%2
                i//=2
            ans.append(sum)

        return ans
