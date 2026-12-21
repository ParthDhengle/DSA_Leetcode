class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n=len(nums)
        l=0
        r=1
        while r<n:
            while nums[l]>=nums[r]:
                r+=1
                if r==n:
                    return l+1
            l+=1
            nums[l]=nums[r]
            r+=1
        return l+1