class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l=1
        r=2
        n=len(nums)
        while r<n:
            while nums[l-1]>=nums[r]:
                r+=1
                if r==n:
                    return l+1
            l+=1
            nums[l]=nums[r]
            r+=1
        return l+1
