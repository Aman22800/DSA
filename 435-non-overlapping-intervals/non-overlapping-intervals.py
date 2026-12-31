class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()

        end = intervals[0][1]
        remove = 0

        for interval in intervals[1:]:
            start = interval[0]

            if start < end:
                remove += 1
                end = min(end, interval[1])
            else:
                end = interval[1]

        return remove