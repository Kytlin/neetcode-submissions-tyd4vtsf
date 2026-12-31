class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = defaultdict(list)
        for u, v, time in times:
            adjList[u].append((time, v))

        queue = deque()
        queue.append((0, k))

        time_map = { k: 0 }
        
        while queue:
            cur_time, cur_node = queue.popleft()
            for edge_time, next_node in adjList[cur_node]:
                next_time = cur_time + edge_time
                if next_node not in time_map or time_map[next_node] > next_time:
                    queue.append((next_time, next_node))
                    time_map[next_node] = next_time

        return max(time_map.values()) if len(time_map) == n else -1

# { 2: 1, 3: 2, 4: 3 }
# [(3, 4)]