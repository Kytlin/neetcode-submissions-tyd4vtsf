class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if image[sr][sc] == color:
            return image
        
        rows, cols = len(image), len(image[0])
        fill_color = image[sr][sc]
        
        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            if image[r][c] == fill_color:
                image[r][c] = color
                
                dfs(r-1, c)
                dfs(r, c-1)
                dfs(r+1, c)
                dfs(r, c+1)

        dfs(sr, sc)
        return image