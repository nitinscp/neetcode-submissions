class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        island_count = 0

        for row in range(rows):
            for col in range(cols):
                grid_val = grid[row][col]
                if grid_val == "1":
                    island_count +=1
                    self.traverse(grid,row,col)
        return island_count

        
    def traverse(self, grid,row, col):

        if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == "1":
            grid[row][col] = 0

            self.traverse(grid, row+1, col)
            self.traverse(grid, row, col+1)
            self.traverse(grid, row-1, col)
            self.traverse(grid, row, col-1)
        
            
