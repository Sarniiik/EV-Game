
import random

from ttt_evo.population import create_population
from ttt_evo.selection import (
    calculate_score,
    run_tournament,
    tournament_selection
)


def test_calculate_score():

    assert calculate_score("X", "X") == 1.0
    assert calculate_score("DRAW", "X") == 0.5
    assert calculate_score("O", "X") == 0.0


def test_tournament_runs_two_matches():

    population = create_population(20, seed=42)

    result = run_tournament(
        population[0],
        population[1],
        rng=random.Random(42)
    )

    assert len(result["match_results"]) == 2
    assert result["winner"] in population


def test_tournament_scores():

    population = create_population(20, seed=42)

    result = run_tournament(
        population[0],
        population[1],
        rng=random.Random(42)
    )

    scores = result["scores"]

    assert scores["A"] + scores["B"] == 2.0


def test_tournament_selection():

    population = create_population(20, seed=42)

    result = tournament_selection(
        population,
        rng=random.Random(100)
    )

    assert result["winner"] in population
