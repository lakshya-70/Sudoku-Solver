#91th github project --> Sudoku Solver
print('-----------Sudoku Solver-----------')
SAMPLE = (
    "530070000"
    "600195000"
    "098000060"
    "800060003"
    "400803001"
    "700020006"
    "060000280"
    "000419005"
    "000080079"
)


def parse_board(text):
    text = "".join(text.split())
    if len(text) != 81:
        return None
    return [
        [0 if c in ".0" else int(c) for c in text[i:i + 9]]
        for i in range(0, 81, 9)
    ]


def print_board(board):
    for r, row in enumerate(board):
        if r % 3 == 0 and r != 0:
            print("-" * 21)
        line = ""
        for c, val in enumerate(row):
            if c % 3 == 0 and c != 0:
                line += "| "
            line += f"{val if val else '.':<2}"
        print(line)


def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def is_valid(board, r, c, num):
    if num in board[r]:
        return False
    if any(board[i][c] == num for i in range(9)):
        return False

    box_r = (r // 3) * 3
    box_c = (c // 3) * 3
    for i in range(box_r, box_r + 3):
        for j in range(box_c, box_c + 3):
            if board[i][j] == num:
                return False
    return True


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    r, c = empty
    for num in range(1, 10):
        if is_valid(board, r, c, num):
            board[r][c] = num
            if solve(board):
                return True
            board[r][c] = 0

    return False


def main():
    print("SUDOKU SOLVER")
    raw = input("Enter 81 characters (0 or . for blanks), or Enter for sample: ").strip()
    board = parse_board(raw if raw else SAMPLE)

    if not board:
        print("Invalid board. Need exactly 81 characters.")
        return

    print("\nPuzzle:")
    print_board(board)

    if solve(board):
        print("\nSolved:")
        print_board(board)
    else:
        print("\nNo solution exists.")


main()