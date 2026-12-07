import bisect

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]
        start = bisect.bisect_left(intervals, newInterval[0], key = lambda x: x[1])
        end = bisect.bisect_right(intervals, newInterval[1], key = lambda x: x[0])

        # print(start, end)
        if start < len(intervals) and newInterval[0] > intervals[start][0]:
            newInterval[0] = intervals[start][0]
        
        if newInterval[1] >= intervals[end-1][0]:
            newInterval[1] = max(newInterval[1], intervals[end-1][1])

        return intervals[:start] + [newInterval] + intervals[end:]