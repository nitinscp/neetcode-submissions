class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        def backtrack(row, col, index):

            if index >= len(word):
                return True
            
            if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or board[row][col] == '#':
                return False

            if board[row][col] == word[index]:
                current_char = board[row][col]
                board[row][col] = '#'
                if backtrack(row+1, col, index+1) or backtrack(row-1, col, index+1) or  backtrack(row, col+1, index+1) or backtrack(row, col-1, index+1):
                    return True

                board[row][col] = current_char
            return False
        
        for row in range(len(board)):
            for col in range(len(board[0])):
                if backtrack(row,col,0):
                    return True
        return False

        