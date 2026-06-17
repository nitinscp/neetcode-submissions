class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m == 1 or n == 1:
            return 1
        memo = {}
        
        def unique_paths(current_row, current_col):
            if current_row == 1 or current_col == 1:
                return 1
            if (current_row, current_col) in memo:
                return memo[(current_row, current_col)]
            count = unique_paths(current_row-1, current_col) + unique_paths(current_row, current_col-1)
            memo[(current_row,current_col)] = count
            return count
        return unique_paths(m,n)

        