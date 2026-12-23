"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        min_earliest_heap = []
        intervals.sort(key=lambda meeting : meeting.start)

        for meeting in intervals:
            if min_earliest_heap and meeting.start >= min_earliest_heap[0]:
                heapq.heappop(min_earliest_heap)
            heapq.heappush(min_earliest_heap, meeting.end)
        
        return len(min_earliest_heap)