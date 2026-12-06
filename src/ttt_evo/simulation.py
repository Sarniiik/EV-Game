
from ttt_evo.core import TicTacToe


def play_game(agent_x, agent_o, verbose=False):
    """
    Run a complete game between two agents.

    Args:
        agent_x: Agent playing as X.
        agent_o: Agent playing as O.
        verbose: Whether to display the game progress.

    Returns:
        A dictionary containing the winner, moves, and final board.
    """

    game = TicTacToe()

    agents = {
        "X": agent_x,
        "O": agent_o
    }

    moves = []

    while not game.is_terminal():

        # Identify the current player
        player = game.current_player

        # Select the corresponding agent
        current_agent = agents[player]

        # Ask the agent to choose an action
        action = current_agent.choose_action(
            game,
            player
        )

        # Apply the selected action
        game.make_move(action)

        # Record the move
        moves.append((player, action))

        if verbose:
            print(f"\nPlayer {player} selected cell {action}")
            game.display()

    result = game.get_result()

    if verbose:
        print("\nGame Over!")
        print("Result:", result)

    return {
        "winner": result,
        "moves": moves,
        "board": game.board.copy()
    }
