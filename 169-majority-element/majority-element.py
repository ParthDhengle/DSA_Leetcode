class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        mp={}
        n =len(nums)
        for num in nums:
            if not mp.get(num):
                mp[num]=0
            mp[num]+=1
            if mp[num]>n/2:
                return num
        print(mp)
            