class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[1]*n
        pref=[1]*n
        suf=[1]*n
        pref[0]=nums[0]
        for i in range(1,n):
            pref[i]=pref[i-1]*nums[i]
        print(pref)
        
        suf[n-1]=nums[n-1]
        for i in range(n-2,-1,-1):
            suf[i]=suf[i+1]*nums[i]
        print(suf)

        ans[0]=suf[1]
        ans[n-1]=pref[n-2]

        for i in range(1,n-1):
            ans[i]=pref[i-1]*suf[i+1]
        return ans

        # for i in range(1,len(nums)):
        #     ans[i]=ans[i-1]*nums[i-1]
        # curr=1
        # for i in range(n-1,-1,-1):
        #     ans[i]=ans[i]*curr
        #     curr*=nums[i]
        
        return ans