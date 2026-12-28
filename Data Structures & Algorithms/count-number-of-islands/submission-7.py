class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        
        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return 

            if grid[i][j] != "1":
                return

            grid[i][j] = "2"
            for step_i, step_j in directions:
                next_i, next_j = i + step_i, j + step_j
                dfs(next_i, next_j)
                    
        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    dfs(i, j)
                    count += 1
        return count