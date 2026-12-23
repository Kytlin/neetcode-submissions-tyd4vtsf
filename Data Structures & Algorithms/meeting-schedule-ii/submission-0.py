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

        room_count, res = 0, 0
        for meeting in intervals:
            while min_earliest_heap and meeting.start >= min_earliest_heap[0]:
                heapq.heappop(min_earliest_heap)
                room_count -= 1           
            heapq.heappush(min_earliest_heap, meeting.end)
            room_count += 1
            res = max(res, room_count)
        
        return res