class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort()
        end=points[0][1]
        n=len(points)
        count=1
        for i in range(1,n):
            if points[i][0]<=end:
                end=min(end,points[i][1])
            else:
                end=points[i][1]
                count+=1
        return count