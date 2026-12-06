
from ttt_evo.agents import Agent, create_random_genome
from ttt_evo.simulation import play_game


def test_game_finishes():

    agent_x = Agent(
        create_random_genome(),
        seed=10
    )

    agent_o = Agent(
        create_random_genome(),
        seed=20
    )

    result = play_game(agent_x, agent_o)

    assert result["winner"] in ("X", "O", "DRAW")


def test_game_has_valid_number_of_moves():

    agent_x = Agent(
        create_random_genome(),
        seed=10
    )

    agent_o = Agent(
        create_random_genome(),
        seed=20
    )

    result = play_game(agent_x, agent_o)

    assert 5 <= len(result["moves"]) <= 9


def test_no_cell_is_played_twice():

    agent_x = Agent(
        create_random_genome(),
        seed=10
    )

    agent_o = Agent(
        create_random_genome(),
        seed=20
    )

    result = play_game(agent_x, agent_o)

    played_cells = [
        action for player, action in result["moves"]
    ]

    assert len(played_cells) == len(set(played_cells))
