import bisect

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])

        N = len(intervals)
        max_upto = [0] * N

        max_upto[0] = 1

        for i in range(1, N):
            # Find earliest-ending interval (lowest index in intervals) 
            # compatible with the ith interval
            # Let j = argmin_{j<=i} s.t. end(j) >= start(i)
            # idx = j + 1 if j exists, 0 otherwise
            idx = bisect.bisect_right(intervals, intervals[i][0], lo=0, hi=i, key=lambda x: x[1])
            if idx == 0:
                max_upto[i] = max_upto[i-1]
            else:
                max_upto[i] = max(max_upto[i-1], 1 + max_upto[idx-1])
        
        return N - max(max_upto)