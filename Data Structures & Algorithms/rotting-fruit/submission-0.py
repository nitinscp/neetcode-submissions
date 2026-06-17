class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        fresh_fruit_count = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row,col))
                if grid[row][col] == 1:
                    fresh_fruit_count += 1
        if fresh_fruit_count == 0:
            return 0
        minutes = -1
        deltas = [(0,1), (0,-1), (1,0), (-1,0)]
        while queue:
            minutes += 1
            queue_length = len(queue)
            for _ in range(queue_length):
                current_row, current_col = queue.popleft()
                
                for dx, dy in deltas:
                    next_row, next_col = current_row + dx, current_col + dy
                    if  (0 <= next_row < len(grid) and 0 <= next_col < len(grid[0]) and grid[next_row][next_col] == 1):
                        
                        queue.append((next_row, next_col))
                        grid[next_row][next_col] = 2
                        fresh_fruit_count -= 1
                    #print(f"processing fresh {fresh_fruit_count} and grid : {grid[next_row][next_col]}")
                #print(f"minutes: {minutes} and current_row and current_col:{current_row} and {current_col}")
          
        #print(f"{fresh_fruit_count}")
        return minutes if fresh_fruit_count == 0 else -1
					
        