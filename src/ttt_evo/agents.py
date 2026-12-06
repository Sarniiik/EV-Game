import random


# Genome structure:
# [bias, win, block, center, corner, open_lines]

GENOME_SIZE = 6


def create_random_genome(rng=None):
    """Generate a random genome."""

    if rng is None:
        rng = random.Random()

    return [
        rng.uniform(-1.0, 1.0)
        for _ in range(GENOME_SIZE)
    ]




WINNING_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]


def get_winner(board):
    """Return the winner of a board, or None."""

    for a, b, c in WINNING_COMBINATIONS:

        if (
            board[a] == board[b]
            == board[c] != " "
        ):
            return board[a]

    return None


def extract_features(game, action, player):
    """Extract features for a candidate action."""

    opponent = "O" if player == "X" else "X"

    # Simulate the candidate move
    next_board = game.board.copy()
    next_board[action] = player

    # Feature 1: Bias
    bias = 1.0

    # Feature 2: Immediate Win
    immediate_win = float(
        get_winner(next_board) == player
    )

    # Feature 3: Block Opponent
    opponent_board = game.board.copy()
    opponent_board[action] = opponent

    block_opponent = float(
        get_winner(opponent_board) == opponent
    )

    # Feature 4: Center
    center = float(action == 4)

    # Feature 5: Corner
    corners = {0, 2, 6, 8}
    corner = float(action in corners)

    # Feature 6: Open Lines
    open_lines = 0

    for a, b, c in WINNING_COMBINATIONS:

        if action in (a, b, c):

            line = [next_board[a],
                    next_board[b],
                    next_board[c]]

            if opponent not in line:
                open_lines += 1

    return [
        bias,
        immediate_win,
        block_opponent,
        center,
        corner,
        float(open_lines)
    ]





class Agent:

    def __init__(self, genome, seed=None):

        if len(genome) != GENOME_SIZE:
            raise ValueError("Invalid genome size")

        self.genome = list(genome)
        self.rng = random.Random(seed)

    def evaluate_action(self, game, action, player):

        features = extract_features(
            game,
            action,
            player
        )

        score = sum(
            weight * feature
            for weight, feature
            in zip(self.genome, features)
        )

        return score

    def choose_action(self, game, player=None):

        if player is None:
            player = game.current_player

        if player not in ("X", "O"):
            raise ValueError("Invalid player")

        if game.is_terminal():
            raise ValueError("Game has already ended")

        legal_actions = game.get_legal_actions()

        if not legal_actions:
            raise ValueError("No legal actions available")

        scores = {
            action: self.evaluate_action(
                game, action, player
            )
            for action in legal_actions
        }

        best_score = max(scores.values())

        best_actions = [
            action
            for action, score in scores.items()
            if score == best_score
        ]

        # Random tie-breaking
        return self.rng.choice(best_actions)
