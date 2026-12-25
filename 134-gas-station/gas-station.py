class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)
        start=0
        total=0
        curr=0
        for i in range(n):
            diff=gas[i]-cost[i]

            curr+=diff
            total+=diff

            if curr<0:
                curr=0
                start=i+1
        if total>=0:
            return start
        return -1