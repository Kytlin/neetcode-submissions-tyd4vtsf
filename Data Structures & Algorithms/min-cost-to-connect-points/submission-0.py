class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        def mdist(x1, y1, x2, y2):
            return abs(x2 - x1) + abs(y2 - y1)

        minDist = []
        x0, y0 = points[0]

        for i, (x, y) in enumerate(points[1:]):
            heapq.heappush(minDist, (mdist(x, y, x0, y0), 0, i+1))

        visited = [0] * n
        visited[0] = 1

        min_cost, edge_count = 0, 0

        while edge_count < n - 1:
            cur_dist, _, j = heapq.heappop(minDist)

            if visited[j] == 1:
                continue

            visited[j] = 1
            min_cost += cur_dist
            edge_count += 1

            x0, y0 = points[j]
            for k, (x, y) in enumerate(points):
                if visited[k] == 0:
                    heapq.heappush(minDist, (mdist(x, y, x0, y0), j, k))

        return min_cost
