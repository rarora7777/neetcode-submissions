class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        R = len(matrix)
        C = len(matrix[0])

        self.sum_mat = matrix

        for r in range(R):
            for c in range(C):
                sum_up = 0 if r == 0 else self.sum_mat[r-1][c]
                sum_left = 0 if c == 0 else self.sum_mat[r][c-1]
                sum_common = 0 if min(r, c) == 0 else self.sum_mat[r-1][c-1]
                self.sum_mat[r][c] += (sum_up + sum_left - sum_common)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        sum_full = self.sum_mat[row2][col2]
        sum_up = 0 if row1 == 0 else self.sum_mat[row1-1][col2]
        sum_left = 0 if col1 == 0 else self.sum_mat[row2][col1-1]
        sum_common = 0 if min(row1, col1) == 0 else self.sum_mat[row1-1][col1-1]
        return sum_full - sum_up - sum_left + sum_common


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)