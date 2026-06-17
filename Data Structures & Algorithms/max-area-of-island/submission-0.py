class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                
                max_area = max(max_area, self.dfs(row,col,grid))
        return max_area

    def dfs(self, row, col, grid)->int:
        if not ( 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == 1) :
            return 0
        grid[row][col] = 0
        count = 1

        count += self.dfs(row+1, col, grid) 
        count += self.dfs(row-1, col, grid)
        count += self.dfs(row, col+1, grid)
        count += self.dfs(row, col-1, grid) 
        return count
        