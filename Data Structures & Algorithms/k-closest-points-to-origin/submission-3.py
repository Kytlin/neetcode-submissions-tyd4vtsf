class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minDist = []

        def eucl(x, y):
            return math.sqrt(x**2 + y**2)

        num_points = 0
        for x, y in points:
            cur_dist = eucl(x, y)
            if num_points == k and minDist[0][0] < -cur_dist:
                heapq.heapreplace(minDist, (-cur_dist, [x, y]))
            elif num_points < k:
                heapq.heappush(minDist, (-cur_dist, [x, y]))
                num_points += 1

        return [point for _, point in minDist]