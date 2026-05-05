import random


board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]


def print_board():

    print()

    for row in board:

        print(" | ".join(row))

        print("-" * 9)


def player_move(player):

    while True:

        try:

            row = int(input(f"{player} Row (0-2): "))

            col = int(input(f"{player} Col (0-2): "))

            if row < 0 or row > 2 or col < 0 or col > 2:

                print("Invalid position")
                continue

            if board[row][col] != " ":

                print("Cell already taken")
                continue

            board[row][col] = player

            break

        except:

            print("Enter numbers only")


def computer_move(computer):

    empty_cells = []

    for row in range(3):

        for col in range(3):

            if board[row][col] == " ":

                empty_cells.append((row, col))

    move = random.choice(empty_cells)

    row, col = move

    board[row][col] = computer

    print(f"\nComputer placed {computer} at ({row}, {col})")


def check_winner(player):

    # Rows
    for row in board:

        if row[0] == row[1] == row[2] == player:
            return True

    # Columns
    for col in range(3):

        if (
            board[0][col] ==
            board[1][col] ==
            board[2][col] ==
            player
        ):
            return True

    # Main diagonal
    if (
        board[0][0] ==
        board[1][1] ==
        board[2][2] ==
        player
    ):
        return True

    # Reverse diagonal
    if (
        board[0][2] ==
        board[1][1] ==
        board[2][0] ==
        player
    ):
        return True

    return False


def board_full():

    for row in board:

        for cell in row:

            if cell == " ":
                return False

    return True


def reset_board():

    global board

    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]


def start_game():

    user = input("Choose X or O: ").upper()

    while user not in ["X", "O"]:

        user = input("Choose only X or O: ").upper()

    if user == "X":
        computer = "O"
    else:
        computer = "X"

    current_player = "X"

    while True:

        print_board()

        if current_player == user:

            player_move(user)

        else:

            computer_move(computer)

        if check_winner(current_player):

            print_board()

            if current_player == user:
                print("You Win 🎉")
            else:
                print("Computer Wins 🤖")

            break

        if board_full():

            print_board()

            print("Match Draw 🤝")

            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


while True:

    print("\n===== TIC TAC TOE =====")

    start_game()

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":

        print("Goodbye 👋")

        break

    reset_board()