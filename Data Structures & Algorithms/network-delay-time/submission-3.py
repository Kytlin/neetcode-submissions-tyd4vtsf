class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj_list = defaultdict(list)
        for u, v, time in times:
            adj_list[u].append((time, v))

        time_heap, time_dict = [(0, k)], {}

        while time_heap:
            time_from_source, node = heapq.heappop(time_heap)

            if node in time_dict:
                continue
            time_dict[node] = time_from_source

            for edge_time, neighbour in adj_list[node]:
                if neighbour not in time_dict:
                    heapq.heappush(time_heap, (time_from_source + edge_time, neighbour))

        if len(time_dict) < n:
            return -1
        return max(time_dict.values())