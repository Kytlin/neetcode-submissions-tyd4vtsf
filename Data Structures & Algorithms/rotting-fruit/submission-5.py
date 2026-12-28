class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(-1,0), (0,-1), (1,0), (0, 1)]

        queue = deque()
        time = 0

        fresh = set()
        
        def bfs():
            nonlocal time

            while fresh and queue:
                num_rotten = len(queue)
                
                for _ in range(num_rotten):
                    i, j = queue.popleft()
                    for step_i, step_j in directions:
                        next_i, next_j = i + step_i, j + step_j
                        if next_i < 0 or next_i >= rows or next_j < 0 or next_j >= cols:
                            continue 
                        if grid[next_i][next_j] != 1:
                            continue

                        grid[next_i][next_j] = 2
                        fresh.remove((next_i, next_j))
                        queue.append((next_i, next_j))

                time += 1

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh.add((i, j))
                if grid[i][j] == 2:
                    queue.append((i,j))

        bfs()
        return time if not fresh else -1