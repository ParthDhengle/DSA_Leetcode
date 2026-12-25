class Solution:
    def candy(self, ratings: list[int]) -> int:
        
        n=len(ratings)
        ans=[1]*n
        i=0

        while i<n:
            if  i>0 and i<n-1 and ratings[i-1] > ratings[i] < ratings[i+1] :
                i+=1
                continue
            if i > 0 and ratings[i - 1] < ratings[i] and (i == n - 1 or ratings[i] <= ratings[i + 1]):
                ans[i]=ans[i-1]+1
            else:
                j=i
                while j<n-1 and ratings[j]>ratings[j+1]:
                    j+=1
                temp=j
                while j>i:
                    j-=1
                    ans[j]=ans[j+1]+1
                if i>0 and ratings[i-1]<ratings[i]:
                    ans[i]=max(ans[i],ans[i-1]+1)
                i=temp
            i+=1
        print(ans)
                    
        return sum(ans)
        
