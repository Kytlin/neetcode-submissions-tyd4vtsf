class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        # Modifies matrix in-place with entries (i,j) being the sum of the entries in rectangle with (0,0) at upper-left corner and (i,j) at lower-right corner

        self.matrix = matrix

        m, n = len(self.matrix), len(self.matrix[0])

        for row in range(m):
            for col in range(n):
                if row > 0:
                    self.matrix[row][col] += self.matrix[row-1][col]
                if col > 0:
                    self.matrix[row][col] += self.matrix[row][col-1]

                if row > 0 and col > 0:
                    self.matrix[row][col] -= self.matrix[row-1][col-1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # To compute per entry, we take the sum of two corner outside rect, and subtract the upper-right corner to handle overcounting
        left_bottom_count = self.matrix[row2][col1-1] if col1 > 0 else 0
        right_upper_count = self.matrix[row1-1][col2] if row1 > 0 else 0
        left_upper_count = self.matrix[row1-1][col1-1] if row1 > 0 and col1 > 0 else 0
        print(self.matrix[row2][col2], left_bottom_count, right_upper_count, left_upper_count)
        
        return self.matrix[row2][col2] - (left_bottom_count + right_upper_count - left_upper_count)


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)