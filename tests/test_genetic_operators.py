
import random

from ttt_evo.agents import Agent
from ttt_evo.genetic_operators import crossover, mutate



def test_crossover_creates_valid_child():
    parent1 = Agent([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    parent2 = Agent([-0.1, -0.2, -0.3, -0.4, -0.5, -0.6])

    seed = 42
    rng = random.Random(seed)

    # Calculate the expected crossover point
    expected_rng = random.Random(seed)
    point = expected_rng.randint(1, 5)

    child = crossover(parent1, parent2, rng)

    assert len(child) == 6
    assert child[:point] == parent1.genome[:point]
    assert child[point:] == parent2.genome[point:]


def test_crossover_does_not_modify_parents():
    genome1 = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    genome2 = [-0.1, -0.2, -0.3, -0.4, -0.5, -0.6]

    parent1 = Agent(genome1)
    parent2 = Agent(genome2)

    crossover(parent1, parent2, random.Random(42))

    assert parent1.genome == genome1
    assert parent2.genome == genome2


def test_mutation_rate_zero():
    genome = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]

    result = mutate(
        genome,
        mutation_rate=0,
        rng=random.Random(42)
    )

    assert result == genome


def test_mutation_rate_one():
    genome = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]

    result = mutate(
        genome,
        mutation_rate=1,
        rng=random.Random(42)
    )

    assert result != genome
    assert all(-1 <= gene <= 1 for gene in result)


def test_mutation_does_not_modify_original():
    genome = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    original = genome.copy()

    mutate(genome, mutation_rate=1, rng=random.Random(42))

    assert genome == original
