class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        
        visited = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def dfs(i, j, idx):
            if idx == len(word):
                return True
            
            for step_i, step_j in directions:
                next_i, next_j = i + step_i, j + step_j
                if (0 <= next_i < m and 0 <= next_j < n and (next_i, next_j) not in visited and 
                      board[next_i][next_j] == word[idx]):
                    visited.add((next_i, next_j))
                    if dfs(next_i, next_j, idx + 1):
                        return True
                    visited.remove((next_i, next_j))

            return False

        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]: 
                    visited.add((i, j))
                    if dfs(i, j, 1):
                        return True
                    visited.clear()

        return False