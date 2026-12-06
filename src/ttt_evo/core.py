
class TicTacToe:

    def __init__(self):
        self.board = [" "] * 9
        self.current_player = "X"

    def get_legal_actions(self):
        return [
            i for i, cell in enumerate(self.board)
            if cell == " "
        ]

    def make_move(self, action):

        if action not in self.get_legal_actions():
            raise ValueError("Invalid move")

        self.board[action] = self.current_player

        self.current_player = (
            "O" if self.current_player == "X" else "X"
        )

    def check_winner(self):

        winning_combinations = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_combinations:

            if (
                self.board[a] == self.board[b]
                == self.board[c] != " "
            ):
                return self.board[a]

        return None

    def is_draw(self):
        return (
            self.check_winner() is None
            and " " not in self.board
        )

    def is_terminal(self):
        return (
            self.check_winner() is not None
            or self.is_draw()
        )

    def get_result(self):

        winner = self.check_winner()

        if winner:
            return winner

        if self.is_draw():
            return "DRAW"

        return None

    def display(self):

        for i in range(0, 9, 3):
            print(" | ".join(self.board[i:i+3]))

            if i < 6:
                print("---------")
