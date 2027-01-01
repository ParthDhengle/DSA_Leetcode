class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n=len(numbers)
        def find_other(i,search):
            l=i+1
            h=n-1
            while l<=h:
                mid=l+((h-l)//2)
                num=numbers[mid]
                if num==search and mid!=i:
                    return mid
                elif num>search:
                    h=mid-1
                else:
                    l=mid+1
            return -1

        for i in range(n):
            curr=numbers[i]
            res=find_other(i,target-curr)
            if res!=-1:
                return [i+1,res+1]
        return [-1,-1]