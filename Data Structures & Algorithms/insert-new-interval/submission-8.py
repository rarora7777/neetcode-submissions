import bisect

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]
        
        # Start merging with the interval whose end time is <= the new interval's
        # start time. Equality is needed because intervals [t0, t1], [t1, t2]
        # are required to be merged by the problem statement.
        start = bisect.bisect_left(intervals, newInterval[0], key = lambda x: x[1])
        # End merging with the last interval whose start time is strictly less than
        # the new intervals end time.
        end = bisect.bisect_right(intervals, newInterval[1], key = lambda x: x[0]) - 1

        if start < len(intervals) and newInterval[0] > intervals[start][0]:
            newInterval[0] = intervals[start][0]
        
        if newInterval[1] >= intervals[end][0]:
            newInterval[1] = max(newInterval[1], intervals[end][1])

        return intervals[:start] + [newInterval] + intervals[(end+1):]