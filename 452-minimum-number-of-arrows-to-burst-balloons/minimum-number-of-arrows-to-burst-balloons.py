class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        end=points[0][1]
        burst=1
        
        for point in points[1:]:
            start=point[0]

            if start<=end:
                continue
            else:
                burst+=1
                end=point[1]
        return burst

