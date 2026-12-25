class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        # Intialize the empty array
        self.prefix = []
        for _ in range(len(matrix)):
            self.prefix.append([0] * len(matrix[0]))

        # Add the prefix values
        for i in range(len(self.prefix)):
            row_sum = 0
            for j in range(len(self.prefix[0])):
                row_sum += matrix[i][j] 
                self.prefix[i][j] = row_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        add = 0
        for i in range(row1, row2 + 1):
            if col1 == 0:
                add += self.prefix[i][col2] - 0
            else:
                add += self.prefix[i][col2] - self.prefix[i][col1 - 1]
        return add