
from ttt_evo.evolution import run_evolution


def test_run_evolution():
    result = run_evolution(
        population_size=20,
        num_generations=30,
        num_games=20,
        seed=42,
    )

    assert len(result["history"]) == 30
    assert len(result["final_population"]) == 20

    assert result["first_best_genome"] is not None
    assert result["final_best_genome"] is not None

    for generation in result["history"]:
        assert 0.0 <= generation["best_fitness"] <= 1.0
        assert 0.0 <= generation["average_fitness"] <= 1.0
