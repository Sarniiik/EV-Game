
from ttt_evo.population import create_population


def test_population_size():

    population = create_population(size=20, seed=42)

    assert len(population) == 20


def test_population_genome_size():

    population = create_population(size=20, seed=42)

    for agent in population:
        assert len(agent.genome) == 6


def test_population_reproducibility():

    pop1 = create_population(size=20, seed=42)
    pop2 = create_population(size=20, seed=42)

    genomes1 = [agent.genome for agent in pop1]
    genomes2 = [agent.genome for agent in pop2]

    assert genomes1 == genomes2


def test_genomes_are_independent():

    population = create_population(size=20, seed=42)

    genomes = [tuple(agent.genome) for agent in population]

    assert len(set(genomes)) > 1
