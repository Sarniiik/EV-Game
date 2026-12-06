
import random

from ttt_evo.agents import Agent, create_random_genome
from ttt_evo.selection import tournament_selection
from ttt_evo.genetic_operators import crossover, mutate


def create_population(size=20, seed=None):
    """
    Create an initial population of random agents.
    """

    rng = random.Random(seed)
    population = []

    for i in range(size):
        genome = create_random_genome(rng)

        agent = Agent(
            genome,
            seed=rng.randint(0, 2**32 - 1)
        )

        population.append(agent)

    return population


def create_next_generation(
    population,
    population_size=20,
    seed=None,
    elite_agent=None,
    mutation_rate=0.1,
    sigma=0.2
):
    """
    Create the next generation using tournament selection,
    crossover, mutation and optional elitism.
    """

    if len(population) < 2:
        raise ValueError("Population must contain at least 2 agents.")

    if population_size < 1:
        raise ValueError("Population size must be positive.")

    rng = random.Random(seed)
    new_population = []

    # Elitism
    if elite_agent is not None:
        elite = Agent(
            elite_agent.genome.copy(),
            seed=rng.randint(0, 2**32 - 1)
        )
        new_population.append(elite)

    # Generate offspring
    while len(new_population) < population_size:

        result1 = tournament_selection(population, rng)
        result2 = tournament_selection(population, rng)

        parent1 = result1["winner"]
        parent2 = result2["winner"]

        child_genome = crossover(
            parent1,
            parent2,
            rng
        )

        child_genome = mutate(
            child_genome,
            mutation_rate=mutation_rate,
            sigma=sigma,
            rng=rng
        )

        child = Agent(
            child_genome,
            seed=rng.randint(0, 2**32 - 1)
        )

        new_population.append(child)

    return new_population
