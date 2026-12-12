
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

board = [" " for i in range(9)]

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


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    data = request.json
    position = data.get("position")

    if not isinstance(position, int) or isinstance(position, bool) or not 0 <= position < 9:
        return jsonify({"error": "Invalid position"}), 400

    if board[position] != " ":
        return jsonify({"error": "Position already occupied"}), 400

    board[position] = "X"

    if check_winner("X"):
        return jsonify({"board": board, "status": "You win!"})

    if " " not in board:
        return jsonify({"board": board, "status": "It's a draw!"})

    computer_move()

    if check_winner("O"):
        status = "Computer wins!"
    elif " " not in board:
        status = "It's a draw!"
    else:
        status = "Your turn!"

    return jsonify({"board": board, "status": status})


@app.route("/restart", methods=["POST"])
def restart():
    global board
    board = [" " for i in range(9)]
    return jsonify({"board": board, "status": "Your turn!"})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
