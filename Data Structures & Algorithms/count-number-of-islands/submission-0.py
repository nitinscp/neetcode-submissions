class Solution:
    def numIslands(self, grid: List[List[str]])-> int:
	

        # Edge Cases in case inputs are not valid
        if not grid or len(grid) == 0:
            return 0
        num_rows = len(grid)
        num_cols = len(grid[0])

        num_islands = 0
        
        #Loop through each cell of the grid and do dfs it it's land(1)
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == "1":
                    self.dfs(grid, row, col)
                    num_islands += 1
        return num_islands

    def dfs(self, grid: List[List[str]], row: int, col: int) -> int:
        directions = {(-1,0), (0,1), (1,0), (0,-1)}
        grid[row][col] = "0"
        for dir_x, dir_y in directions:
            next_row = row + dir_x
            next_col = col + dir_y
            if self.is_within_bound_and_land(grid, next_row, next_col):
                self.dfs(grid, next_row, next_col)
        
                    
    def is_within_bound_and_land(self, grid: List[List[str]], row: int, col: int) -> bool:
        
        if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
            return False
        return grid[row][col] != "0"

        