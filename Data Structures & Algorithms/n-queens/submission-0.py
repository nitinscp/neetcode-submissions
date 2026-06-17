class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        output = []
        def backtrack(row, queen_placed):

            if row == n:
                current_placement = []
                for col in queen_placed:
                    placement = ['.'] *n
                    placement[col] = 'Q'
                    current_placement.append("".join(placement))
                print(f" queen_placed: {queen_placed}")
                output.append(current_placement)
                return
            
            for col in range(n):
                
                placed_row = 0
                is_valid = True
                for placed_col in queen_placed:

                    if placed_col == col or (placed_row + placed_col) == (row + col) or (placed_row-placed_col) == (row-col):
                        is_valid = False
                        break
                    placed_row += 1
                if is_valid:
                    queen_placed.append(col)
                    backtrack(row+1, queen_placed)
                    queen_placed.pop() # check for .remove() also
        
        backtrack(0,[])

        return output


        