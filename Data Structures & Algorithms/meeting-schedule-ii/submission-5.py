"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        events = {}

        for iv in intervals:
            events[iv.start] = events.get(iv.start, 0) + 1
            events[iv.end] = events.get(iv.end, 0) - 1
        
        max_rooms = 0
        cur_rooms = 0
        for time in sorted(events.keys()):
            cur_rooms = cur_rooms + events[time]
            max_rooms = max(cur_rooms, max_rooms)
        
        return max_rooms
