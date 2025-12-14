# -------------------------------
# SUDOKU SOLVER USING BACKTRACKING
# -------------------------------

def print_board(board):
    for row in board:
        print(" ".join(str(num) for num in row))


def find_empty(board):
    """Find the next empty cell (represented by 0)."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c  # row, column
    return None


def is_valid(board, num, pos):
    """Check if placing 'num' at 'pos' is valid."""
    row, col = pos

    # Check row
    if num in board[row]:
        return False

    # Check column
    for r in range(9):
        if board[r][col] == num:
            return False

    # Check 3×3 box
    box_x = col // 3
    box_y = row // 3

    for r in range(box_y * 3, box_y * 3 + 3):
        for c in range(box_x * 3, box_x * 3 + 3):
            if board[r][c] == num:
                return False

    return True


def solve(board):
    """Solve Sudoku using backtracking."""
    empty = find_empty(board)
    if not empty:
        return True  # Puzzle solved
    row, col = empty

    for num in range(1, 10):  # Try 1 to 9
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0  # Undo move (backtrack)

    return False


# -------------------------------
# MAIN PART: Example Sudoku Input
# -------------------------------
sudoku_board = [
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

print("🧩 Solving Sudoku...\n")

if solve(sudoku_board):
    print("✅ Sudoku Solved Successfully!\n")
    print_board(sudoku_board)
else:
    print("❌ No solution exists for this puzzle.")
