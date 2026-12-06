
from ttt_evo.core import TicTacToe
from ttt_evo.agents import Agent, create_random_genome


def test_random_genome():

    genome = create_random_genome()

    assert len(genome) == 6
    assert all(-1 <= w <= 1 for w in genome)


def test_agent_selects_legal_action():

    game = TicTacToe()

    genome = create_random_genome()
    agent = Agent(genome, seed=42)

    action = agent.choose_action(game)

    assert action in game.get_legal_actions()


def test_agent_finds_winning_move():

    game = TicTacToe()

    game.board = [
        "X", "X", " ",
        "O", "O", " ",
        " ", " ", " "
    ]

    game.current_player = "X"

    genome = [0, 10, 0, 0, 0, 0]
    agent = Agent(genome, seed=42)

    action = agent.choose_action(game)

    assert action == 2


def test_agent_blocks_opponent():

    game = TicTacToe()

    game.board = [
        "X", "X", " ",
        "O", " ", " ",
        " ", " ", " "
    ]

    game.current_player = "O"

    genome = [0, 0, 10, 0, 0, 0]
    agent = Agent(genome, seed=42)

    action = agent.choose_action(game)

    assert action == 2
