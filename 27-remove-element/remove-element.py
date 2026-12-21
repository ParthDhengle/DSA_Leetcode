class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        l=0
        n=len(nums)
        r=n-1
        count=0
        while l<=r:
            if nums[r]==val:
                r-=1
                count+=1
                continue
            elif nums[l]==val:
                nums[l]=nums[r]
                r-=1
                l+=1
                count+=1
                continue
            l+=1
        return n-count