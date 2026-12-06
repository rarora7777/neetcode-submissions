import bisect

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])

        N = len(intervals)
        # This array stores the max. number of non-overlapping intervals
        # max_upto[i] = max. non-overlap in intervals[0...i] (i inclusive)
        max_upto = [0] * N

        max_upto[0] = 1

        for i in range(1, N):
            # Find earliest-ending interval (lowest index in intervals) 
            # compatible with the ith interval. This is equivalent to finding
            # the earliest-ending incompatible interval and subtracting 1. That is,
            # idx = -1 + argmin_{j<=i} s.t. end(j) > start(i)
            idx = bisect.bisect_right(intervals, intervals[i][0], lo=0, hi=i, key=lambda x: x[1])
            # No compatible interval: so we have to skip this.
            if idx == 0:
                max_upto[i] = max_upto[i-1]
            # A compatible interval was found. We have two choices:
            # Either skip the ith interval
            # Or add the ith interval after the last compatible interval
            else:
                max_upto[i] = max(max_upto[i-1], 1 + max_upto[idx-1])
        
        # Wherever we achieved the max. number of non-overlapping intervals,
        # we can remove the other N - max_upto(i) intervals.
        return N - max(max_upto)