class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        
        visited = set()
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        
        def dfs(i, j):
            visited.add((i, j))
            for step_i, step_j in directions:
                next_i, next_j = i + step_i, j + step_j
                if (0 <= next_i < m and 0 <= next_j < n and 
                      grid[next_i][next_j] == "1" and 
                      (next_i, next_j) not in visited):
                    dfs(next_i, next_j)
                    
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in visited:
                    dfs(i, j)
                    count += 1
        return count