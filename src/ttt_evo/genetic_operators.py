
import random


def crossover(parent1, parent2, rng=None):
    if rng is None:
        rng = random.Random()

    genome1 = parent1.genome
    genome2 = parent2.genome

    if len(genome1) != len(genome2):
        raise ValueError("Parent genomes must have equal lengths.")

    if len(genome1) < 2:
        raise ValueError("Genome must contain at least two genes.")

    # Select a random crossover point
    point = rng.randint(1, len(genome1) - 1)

    child_genome = (
        genome1[:point] +
        genome2[point:]
    )

    return child_genome


def mutate(
    genome,
    mutation_rate=0.1,
    sigma=0.2,
    rng=None
):
    if rng is None:
        rng = random.Random()

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Mutation rate must be between 0 and 1.")

    if sigma < 0:
        raise ValueError("Sigma cannot be negative.")

    mutated_genome = genome.copy()

    for i in range(len(mutated_genome)):
        if rng.random() < mutation_rate:
            noise = rng.gauss(0, sigma)

            mutated_genome[i] += noise

            # Keep genes in [-1, 1]
            mutated_genome[i] = max(
                -1.0,
                min(1.0, mutated_genome[i])
            )

    return mutated_genome
