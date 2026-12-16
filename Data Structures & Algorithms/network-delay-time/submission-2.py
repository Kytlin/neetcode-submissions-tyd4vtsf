class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        min_time = [-1] * (n + 1)

        adj_list = [[] for _ in range(n+1)]
        for u, v, time in times:
            adj_list[u].append((time, v))

        time_heap = [(0, k)]

        while time_heap:
            time_from_source, node = heapq.heappop(time_heap)

            if min_time[node] != -1:
                continue
            min_time[node] = time_from_source

            for edge_time, neighbour in adj_list[node]:
                if min_time[neighbour] == -1:
                    heapq.heappush(time_heap, (time_from_source + edge_time, neighbour))

        res = 0
        for node in range(1,n+1):
            if min_time[node] == -1:
                return -1
            res = max(res, min_time[node])

        return res