class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        k%=n
        right=nums[:n-k]
        left=nums[n-k:]
        nums[:]=left+right
        return 
        