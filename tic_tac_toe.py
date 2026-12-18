"""
CSE 211 - Computer Programming - Final Project
Tic-Tac-Toe with Scoreboard and Rule-Based CPU

Student Name: Ammar Emad Sallam
Student ID:   120250063
"""

# Constants for board dimensions and cell symbols
BOARD_SIZE = 3
EMPTY_CELL = " "
PLAYER_X = "X"
PLAYER_O = "O"


def create_board():
    """Build and return an empty 3x3 board represented as a nested list."""
    board = []
    for _ in range(BOARD_SIZE):
        row = [EMPTY_CELL] * BOARD_SIZE
        board.append(row)
    return board


def copy_board(board):
    """Return an independent copy of the board so hypothetical moves do not mutate the real board."""
    copied = []
    for row in board:
        copied.append(row[:])
    return copied


def display_board(board):
    """Print a clean, formatted 3x3 board with 1-based row and column numbers."""
    print()
    # Print column headers (1  2  3)
    header = "    " + "   ".join(str(col_idx + 1) for col_idx in range(BOARD_SIZE))
    print(header)

    # Print each row using enumerate() to show 1-based row numbers
    for row_idx, row in enumerate(board):
        formatted_cells = []
        for _, cell in enumerate(row):
            formatted_cells.append(f" {cell} ")
        print(f" {row_idx + 1} " + "|".join(formatted_cells))

        # Print horizontal divider between rows, but not after the last row
        if row_idx < BOARD_SIZE - 1:
            print("   " + "+".join(["---"] * BOARD_SIZE))
    print()


def select_mode():
    """Prompt the user to choose a game mode and validate the input."""
    while True:
        print("Select mode:")
        print("1. Player vs. Player")
        print("2. Player vs. Computer")
        raw_choice = input("Choice: ").strip()

        if not raw_choice:
            print("Input cannot be empty. Please enter 1 or 2.\n")
            continue

        try:
            choice = int(raw_choice)
        except ValueError:
            print("Invalid input. Please enter the number 1 or 2.\n")
            continue

        if choice in (1, 2):
            return choice

        print("Invalid mode choice. Please enter 1 or 2.\n")


def get_move(board, prompt_label):
    """
    Read and validate a row and column (1-3) from a human player.
    Returns a 0-indexed (row, col) tuple.
    """
    while True:
        raw_input = input(f"{prompt_label} move (row column): ").strip()

        # Reject empty input (just pressing Enter)
        if not raw_input:
            print("Input cannot be empty. Please enter two whole numbers between 1 and 3 (e.g., 2 3).")
            continue

        parts = raw_input.split()

        # Reject if fewer or more than two values were entered
        if len(parts) != 2:
            print("Invalid format. Please enter exactly two whole numbers separated by a space (e.g., 2 3).")
            continue

        # Convert inputs to integers safely using try/except
        try:
            row = int(parts[0])
            col = int(parts[1])
        except ValueError:
            print("Please enter two whole numbers between 1 and 3.")
            continue

        # Check that coordinates are within the valid 1-3 range
        if not (1 <= row <= BOARD_SIZE and 1 <= col <= BOARD_SIZE):
            print(f"Out of range. Row and column must both be between 1 and {BOARD_SIZE}.")
            continue

        # Convert to 0-based indices and check if the cell is free
        row_idx = row - 1
        col_idx = col - 1
        if board[row_idx][col_idx] != EMPTY_CELL:
            print("That cell is already taken. Try again.")
            continue

        return row_idx, col_idx


def check_winner(board, mark):
    """Check all rows, columns, and both diagonals for a win using loops and enumerate()."""
    # Check all rows
    for _, row in enumerate(board):
        row_win = True
        for _, cell in enumerate(row):
            if cell != mark:
                row_win = False
                break
        if row_win:
            return True

    # Check all columns
    for col_idx in range(BOARD_SIZE):
        col_win = True
        for _, row in enumerate(board):
            if row[col_idx] != mark:
                col_win = False
                break
        if col_win:
            return True

    # Check main diagonal (top-left to bottom-right) and anti-diagonal (top-right to bottom-left)
    main_diag_win = True
    anti_diag_win = True
    for row_idx, row in enumerate(board):
        if row[row_idx] != mark:
            main_diag_win = False
        if row[BOARD_SIZE - 1 - row_idx] != mark:
            anti_diag_win = False

    if main_diag_win or anti_diag_win:
        return True

    return False


def is_board_full(board):
    """Return True if every cell on the board is occupied, otherwise False."""
    for row in board:
        for cell in row:
            if cell == EMPTY_CELL:
                return False
    return True


def find_winning_move(board, mark):
    """
    Search for a free cell that immediately wins for `mark`.
    Tests each candidate move on a copy of the board so the real board is unchanged.
    Returns (row_idx, col_idx) if found, or None otherwise.
    """
    for row_idx, row in enumerate(board):
        for col_idx, cell in enumerate(row):
            if cell == EMPTY_CELL:
                test_board = copy_board(board)
                test_board[row_idx][col_idx] = mark
                if check_winner(test_board, mark):
                    return row_idx, col_idx
    return None


def cpu_move(board, cpu_mark, human_mark):
    """
    Choose the CPU's move following the 5 priority rules:
    1. Win if possible.
    2. Block the human from winning on their next turn.
    3. Take the center cell if free.
    4. Take any free corner cell.
    5. Take any remaining free cell.
    Returns a 0-indexed (row, col) tuple.
    """
    # Rule 1: Win if the CPU can complete a line this move
    winning_cell = find_winning_move(board, cpu_mark)
    if winning_cell is not None:
        win_row, win_col = winning_cell
        return win_row, win_col

    # Rule 2: Block if the human could complete a line on their next move
    blocking_cell = find_winning_move(board, human_mark)
    if blocking_cell is not None:
        block_row, block_col = blocking_cell
        return block_row, block_col

    # Rule 3: Take the center cell if it is free
    center = BOARD_SIZE // 2
    if board[center][center] == EMPTY_CELL:
        return center, center

    # Rule 4: Take any free corner
    corners = [
        (0, 0),
        (0, BOARD_SIZE - 1),
        (BOARD_SIZE - 1, 0),
        (BOARD_SIZE - 1, BOARD_SIZE - 1),
    ]
    for corner_row, corner_col in corners:
        if board[corner_row][corner_col] == EMPTY_CELL:
            return corner_row, corner_col

    # Rule 5: Take any remaining free cell
    for row_idx, row in enumerate(board):
        for col_idx, cell in enumerate(row):
            if cell == EMPTY_CELL:
                return row_idx, col_idx

    return None


def play_round(mode):
    """
    Run a single round of Tic-Tac-Toe for the selected mode.
    Returns PLAYER_X, PLAYER_O, or "draw".
    """
    board = create_board()
    current_mark = PLAYER_X
    round_active = True
    result = "draw"

    display_board(board)

    while round_active:
        if mode == 1:
            # Player vs. Player mode
            label = "Player 1 (X)" if current_mark == PLAYER_X else "Player 2 (O)"
            row, col = get_move(board, label)
        else:
            # Player vs. Computer mode (Human = X, CPU = O)
            if current_mark == PLAYER_X:
                row, col = get_move(board, "Your")
            else:
                row, col = cpu_move(board, PLAYER_O, PLAYER_X)
                print(f"Computer plays: {row + 1} {col + 1}")

        # Place the mark on the real board and show the updated state
        board[row][col] = current_mark
        display_board(board)

        # Check for a win
        if check_winner(board, current_mark):
            result = current_mark
            round_active = False
            break

        # Check for a draw
        if is_board_full(board):
            result = "draw"
            round_active = False
            break

        # Switch to the other player
        current_mark = PLAYER_O if current_mark == PLAYER_X else PLAYER_X

    return result


def show_scoreboard(scores, mode):
    """Display the session scoreboard formatted for the active game mode."""
    print("----- Scoreboard -----")
    if mode == 2:
        print(
            f"Wins: {scores['wins']}   "
            f"Losses: {scores['losses']}   "
            f"Draws: {scores['draws']}"
        )
    else:
        print(
            f"Player 1 (X) Wins: {scores['p1_wins']}   "
            f"Player 2 (O) Wins: {scores['p2_wins']}   "
            f"Draws: {scores['draws']}"
        )
    print()


def ask_play_again():
    """Ask the user whether to play another round and validate the response."""
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Invalid input. Please enter 'y' for yes or 'n' for no.")


def main():
    """Main program loop managing mode selection, rounds, scoreboard, and replay."""
    print("====================================")
    print("   Tic-Tac-Toe with Scoreboard & CPU")
    print("====================================\n")

    # Separate session scoreboards for each mode so stats remain accurate if the user switches modes
    pvc_scores = {"wins": 0, "losses": 0, "draws": 0}
    pvp_scores = {"p1_wins": 0, "p2_wins": 0, "draws": 0}

    keep_playing = True
    while keep_playing:
        mode = select_mode()
        result = play_round(mode)

        if mode == 2:
            if result == PLAYER_X:
                print("You win this round!\n")
                pvc_scores["wins"] += 1
            elif result == PLAYER_O:
                print("Computer wins this round!\n")
                pvc_scores["losses"] += 1
            else:
                print("This round is a draw!\n")
                pvc_scores["draws"] += 1
            show_scoreboard(pvc_scores, mode)
        else:
            if result == PLAYER_X:
                print("Player 1 (X) wins this round!\n")
                pvp_scores["p1_wins"] += 1
            elif result == PLAYER_O:
                print("Player 2 (O) wins this round!\n")
                pvp_scores["p2_wins"] += 1
            else:
                print("This round is a draw!\n")
                pvp_scores["draws"] += 1
            show_scoreboard(pvp_scores, mode)

        if not ask_play_again():
            keep_playing = False
            break
        print()

    print("Thanks for playing! Goodbye.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited. Goodbye!")
