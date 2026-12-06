from ttt_evo.population import (
    create_population,
    create_next_generation
)


def test_create_next_generation():

    population = create_population(
        size=20,
        seed=42
    )

    elite = population[0]

    new_population = create_next_generation(
        population,
        population_size=20,
        seed=100,
        elite_agent=elite
    )

    assert len(new_population) == 20

    assert new_population[0].genome == elite.genome

    print("Evolutionary cycle completed!")