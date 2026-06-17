class Solution:
    def solve(self, board: List[List[str]]) -> None:

        # 3 steps
        #1. find all the 'O' on borders
        #2. Do DFS from all these cells to find the conneted 'O'.
        #3  During DFS, make all these cells as S(safe)
        #4. Traverse the complete matrix, flip all the 'O' to 'X' and all the 'S' back to 'O'

        total_row = len(board)
        total_col = len(board[0])

        #take queue
        boarder_nodes = []

        for index in range(total_row):
            if board[index][0] == 'O':
                self.dfs(index,0, board)
            if board[index][total_col-1] == 'O':
                self.dfs(index,total_col-1, board)
        for index in range(1, total_col-1):
            if board[0][index] == 'O':
                self.dfs(0, index, board)
            if board[total_row-1][index] == 'O':
                self.dfs(total_row-1,index, board)
        
        for row in range(total_row):
            for col in range(total_col):
                if board[row][col] == 'O':
                    board[row][col] = 'X'
                if board[row][col] == 'S':
                    board[row][col] = 'O'
        
    def dfs(self, row, col, board):
        board[row][col] = 'S'

        for dx, dy in [(0,-1),(-1,0),(1,0),(0,1)]:
            next_row = row + dx
            next_col = col + dy
            if next_row >= 0 and next_row < len(board) and next_col >= 0 and next_col < len(board[0]) :
                if board[next_row][next_col] == 'O':
                    self.dfs(next_row, next_col, board)
        

            

            
        