class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        
        stack = []

        def dfs(i, j):
            stack.append((i, j))
            while stack:
                cur_i, cur_j = stack.pop()
                grid[cur_i][cur_j] = "2"
                for step_i, step_j in directions:
                    next_i, next_j = cur_i + step_i, cur_j + step_j
                    if next_i < 0 or next_i >= rows or next_j < 0 or next_j >= cols:
                        continue 

                    if grid[next_i][next_j] != "1":
                        continue

                    stack.append((next_i, next_j))
                    
        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    dfs(i, j)
                    count += 1
        return count