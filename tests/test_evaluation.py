
from ttt_evo.population import create_population
from ttt_evo.evaluation import evaluate_agent


def test_evaluate_agent():

    population = create_population(
        size=20,
        seed=42
    )

    agent = population[0]

    result = evaluate_agent(
        agent,
        num_games=20,
        seed=100
    )

    assert result["total_games"] == 20

    assert (
        result["wins"]
        + result["draws"]
        + result["losses"]
        == 20
    )

    assert 0 <= result["fitness"] <= 1

    print("Evaluation result:", result)





from ttt_evo.population import create_population
from ttt_evo.evaluation import (
    RandomAgent,
    evaluate_population
)


def test_evaluate_population():

    population = create_population(
        size=20,
        seed=42
    )

    opponent = RandomAgent(seed=999)

    stats = evaluate_population(
        population,
        opponent=opponent,
        num_games=20,
        seed=100
    )

    assert len(stats["results"]) == 20

    assert 0 <= stats["best_fitness"] <= 1

    assert 0 <= stats["average_fitness"] <= 1

    assert stats["best_agent"] in population

    assert stats["best_fitness"] == max(
        r["fitness"] for r in stats["results"]
    )
