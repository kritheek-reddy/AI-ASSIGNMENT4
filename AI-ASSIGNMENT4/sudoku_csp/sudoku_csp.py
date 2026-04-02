def print_board(board):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("- - - - - - - - - - - -")
        for c in range(9):
            if c % 3 == 0 and c != 0:
                print("| ", end="")
            if c == 8:
                print(board[r][c])
            else:
                print(str(board[r][c]) + " ", end="")

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board, num, pos):
    # Check row
    if num in board[pos[0]]: return False
    
    # Check column
    if num in [board[i][pos[1]] for i in range(9)]: return False
    
    # Check 3x3 box
    box_x = pos[1] // 3
    box_y = pos[0] // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False
    return True

def solve_sudoku(board):
    empty = find_empty(board)
    if not empty:
        return True # Puzzle solved
    
    row, col = empty
    
    for i in range(1, 10):
        if is_valid(board, i, (row, col)):
            board[row][col] = i
            
            if solve_sudoku(board):
                return True
                
            board[row][col] = 0 # Backtrack
            
    return False

if __name__ == "__main__":
    # Sample unresolved Sudoku Board (0 represents empty space)
    sample_board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    print("--- Original Sudoku Board ---")
    print_board(sample_board)
    solve_sudoku(sample_board)
    print("\n--- Solved Sudoku Board ---")
    print_board(sample_board)
