class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l,h=0,len(numbers)-1
        while l<h:
            total=numbers[l]+numbers[h]
            if total==target:
                return [l+1,h+1]
            elif total>target:
                h-=1
            else:
                l+=1
