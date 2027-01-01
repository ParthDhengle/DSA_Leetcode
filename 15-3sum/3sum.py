class Solution:

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n=len(nums)
        ans=[]

        for i in range(n-2):
            curr=nums[i]
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            h=n-1
            while l<h:
                total=nums[i]+nums[l]+nums[h]
                if total==0:
                    ans.append([nums[i],nums[l],nums[h]])
                    l+=1
                    h-=1
                    while l < h and nums[l] == nums[l - 1]:
                        l += 1

                    while l < h and nums[h] == nums[h + 1]:
                        h -= 1
                elif total>0:
                    h-=1
                else:
                    l+=1
        return ans