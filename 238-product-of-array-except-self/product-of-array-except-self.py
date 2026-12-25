class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[1]*n
        pref=[1]*n
        suf=[1]*n
        pref[0]=nums[0]
        for i in range(1,n):
            pref[i]=pref[i-1]*nums[i]
        
        curr=1
        for i in range(n-1,0,-1):
            ans[i]=pref[i-1]* curr
            curr=curr * nums[i]
        ans[0]=curr
        return ans

        # for i in range(1,len(nums)):
        #     ans[i]=ans[i-1]*nums[i-1]
        # curr=1
        # for i in range(n-1,-1,-1):
        #     ans[i]=ans[i]*curr
        #     curr*=nums[i]
        
        return ans