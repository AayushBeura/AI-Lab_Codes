def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] == 'X':
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 'X':
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 'X':
            return False
        i -= 1
        j += 1

    return True


def print_board(board, solution_number):
    print(f"\nSolution {solution_number}:")
    for row in board:
        print(" ".join(row))


def solve_nqueens(board, row, n, solutions):
    if row == n:
        solutions[0] += 1
        print_board(board, solutions[0])
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 'X'
            solve_nqueens(board, row + 1, n, solutions)
            board[row][col] = '.'  # Backtrack


def main():
    n = int(input("Enter the size of the chessboard (N): "))

    board = [['.' for _ in range(n)] for _ in range(n)]
    solutions = [0]

    solve_nqueens(board, 0, n, solutions)

    if solutions[0] == 0:
        print("\nNo solutions exist.")
    else:
        print(f"\nTotal solutions: {solutions[0]}")


if __name__ == "__main__":
    print("2305185: Aayush Beura")
    main()