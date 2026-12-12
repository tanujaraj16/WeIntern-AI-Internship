
# Task 3: Tic-Tac-Toe

board = [" " for i in range(9)]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def make_move(position, player):
    if board[position] == " ":
        board[position] = player
        return True
    return False


def check_winner(player):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combination in winning_combinations:
        if all(board[i] == player for i in combination):
            return True

    return False
    
def minimax(is_maximizing):

    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if " " not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                score = minimax(False)

                board[i] = " "

                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                score = minimax(True)

                board[i] = " "

                best_score = min(best_score, score)

        return best_score
    
def computer_move():
    best_score = -float("inf")
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"




def play_game():
    print("Welcome to Tic-Tac-Toe!")
    print("You are X and Computer is O")

    while True:
        display_board()

        # Human move
        try:
            position = int(input("Enter position (1-9): ")) - 1

            if position < 0 or position > 8:
                print("Choose between 1 and 9.")
                continue

            if not make_move(position, "X"):
                print("Position already occupied!")
                continue

        except ValueError:
            print("Enter a valid number.")
            continue

        if check_winner("X"):
            display_board()
            print("Congratulations! You win!")
            break

        if " " not in board:
            display_board()
            print("It's a draw!")
            break

        # Computer move
        print("Computer is thinking...")
        computer_move()

        if check_winner("O"):
            display_board()
            print("Computer wins!")
            break

        if " " not in board:
            display_board()
            print("It's a draw!")
            break


play_game()
