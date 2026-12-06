
import random

from ttt_evo.simulation import play_game


def calculate_score(result, player):
    """
    Calculate tournament points for one player.

    Win  = 1
    Draw = 0.5
    Loss = 0
    """

    if result == player:
        return 1.0

    if result == "DRAW":
        return 0.5

    return 0.0


def run_tournament(agent_a, agent_b, rng=None):
    """
    Run two matches with swapped player positions.
    """

    if rng is None:
        rng = random.Random()

    scores = {
        "A": 0.0,
        "B": 0.0
    }

    # Match 1: A plays X, B plays O
    result_1 = play_game(agent_a, agent_b)

    scores["A"] += calculate_score(
        result_1["winner"], "X"
    )

    scores["B"] += calculate_score(
        result_1["winner"], "O"
    )

    # Match 2: B plays X, A plays O
    result_2 = play_game(agent_b, agent_a)

    scores["B"] += calculate_score(
        result_2["winner"], "X"
    )

    scores["A"] += calculate_score(
        result_2["winner"], "O"
    )

    # Determine tournament winner
    if scores["A"] > scores["B"]:
        winner = agent_a

    elif scores["B"] > scores["A"]:
        winner = agent_b

    else:
        # Random tie-breaking
        winner = rng.choice([agent_a, agent_b])

    return {
        "winner": winner,
        "scores": scores,
        "match_results": [
            result_1["winner"],
            result_2["winner"]
        ]
    }



def tournament_selection(population, rng=None):
    """
    Randomly select two distinct agents,
    run a tournament, and return the winner.
    """

    if len(population) < 2:
        raise ValueError(
            "Population must contain at least 2 agents"
        )

    if rng is None:
        rng = random.Random()

    agent_a, agent_b = rng.sample(population, 2)

    tournament_result = run_tournament(
        agent_a,
        agent_b,
        rng
    )

    return tournament_result
