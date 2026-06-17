class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    queue.append((row,col))
        direction = [(-1,0),(0,-1),(0,1),(1,0)]
        while queue:
            current_row, current_col = queue.popleft()

            for dir_x, dir_y in direction:
                next_row = current_row + dir_x
                next_col = current_col + dir_y
                if not (0 <= next_row < len(grid) and 0 <= next_col < len(grid[0]) and grid[next_row][next_col] == 2147483647):
                    continue
                if grid[next_row][next_col] > grid[current_row][current_col] + 1:
                    grid[next_row][next_col] = grid[current_row][current_col] + 1
                    queue.append((next_row,next_col))

            



        