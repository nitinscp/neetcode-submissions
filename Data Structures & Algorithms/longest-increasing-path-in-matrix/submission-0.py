class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        memo = {}

        def solve(row, col)->int:

            
            state = (row,col)

            if state in memo:
                return memo[state]
            
            count = 1

            if (row - 1) >= 0 and matrix[row-1][col] > matrix[row][col]:
                count = max(count, 1 + solve(row-1,col))
            if (col-1) >=0 and matrix[row][col-1] > matrix[row][col]:
                count = max(count, 1 + solve(row, col-1))
            if (row + 1) < len(matrix) and matrix[row+1][col] > matrix[row][col]:
                count = max(count, 1 + solve(row+1,col))
            if (col + 1) < len(matrix[0]) and matrix[row][col+1] > matrix[row][col]:
                count = max(count, 1 + solve(row,col+1))
            
            memo[state] = count
            return count
        max_val = 0
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                max_val = max(max_val, solve(row,col))
        return max_val
            

        