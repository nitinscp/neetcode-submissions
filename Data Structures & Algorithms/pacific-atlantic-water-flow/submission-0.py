class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        if not heights or len(heights) == 0:
            return [[]]

        num_rows = len(heights)
        num_cols = len(heights[0])

        pacific_islands = [[-1]*(num_cols) for _ in range (num_rows)]
        # Pacific Islands
        queue = deque()
        for col in range(len(heights[0])):
            queue.append((0,col))
            pacific_islands[0][col] = 0
        for row in range(num_rows) :
            queue.append((row,0))
            pacific_islands[row][0] = 0
        directions = {(0,1), (0,-1),(1,0),(-1,0)}
        while queue:
            row, col = queue.popleft()

            for dir in directions:
                next_row = row + dir[0]
                next_col = col + dir[1]
                if next_row >=0 and next_row < num_rows and next_col >= 0 and next_col < num_cols and pacific_islands[next_row][next_col] == -1 and heights[next_row][next_col] >= heights[row][col]:
                    pacific_islands[next_row][next_col] = 0
                    queue.append((next_row, next_col))
        

        queue = deque()
        atlantic_islands = [[-1]*(num_cols) for _ in range (num_rows)]
        for col in range(len(heights[0])):
            queue.append((num_rows-1,col))
            atlantic_islands[num_rows-1][col] = 1
        for row in range(num_rows) :
            queue.append((row,num_cols-1))
            atlantic_islands[row][num_cols-1] = 1

        while queue:
            row, col = queue.popleft()

            for dir in directions:
                next_row = row + dir[0]
                next_col = col + dir[1]
                if next_row >=0 and next_row < num_rows and next_col >= 0 and next_col < num_cols and atlantic_islands[next_row][next_col] == -1 and heights[next_row][next_col] >= heights[row][col]:
                    atlantic_islands[next_row][next_col] = 1
                    queue.append((next_row, next_col))
        output = []
        for row in range(num_rows):
            for col in range(num_cols):
                if pacific_islands[row][col] == 0 and atlantic_islands[row][col] == 1:
                    output.append([row,col])
        return output



        