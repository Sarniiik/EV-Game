
import random

from ttt_evo.simulation import play_game


class RandomAgent:
    """
    An agent that selects a random legal action.
    """

    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def choose_action(self, game, player=None):
        legal_actions = game.get_legal_actions()

        if not legal_actions:
            raise ValueError("No legal actions available")

        return self.rng.choice(legal_actions)



def evaluate_agent(
    agent,
    num_games=20,
    seed=None,
    opponent=None
):
    """
    Evaluate an agent against a fixed opponent.

    Fitness = (Wins + 0.5 * Draws) / Total Games
    """

    if num_games < 1:
        raise ValueError("Number of games must be positive")

    rng = random.Random(seed)

    if opponent is None:
        opponent = RandomAgent(
            seed=rng.randint(0, 2**32 - 1)
        )

    wins = 0
    draws = 0
    losses = 0

    for i in range(num_games):

        if i % 2 == 0:
            result = play_game(agent, opponent)
            agent_symbol = "X"
        else:
            result = play_game(opponent, agent)
            agent_symbol = "O"

        winner = result["winner"]

        if winner == agent_symbol:
            wins += 1
        elif winner == "DRAW":
            draws += 1
        else:
            losses += 1

    fitness = (wins + 0.5 * draws) / num_games

    return {
        "fitness": fitness,
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "total_games": num_games
    }


def evaluate_population(
    population,
    opponent,
    num_games=20,
    seed=None
):
    """
    Evaluate all agents against the same fixed opponent.
    Return individual results and population statistics.
    """

    if not population:
        raise ValueError("Population cannot be empty")

    rng = random.Random(seed)

    results = []

    for agent in population:

        result = evaluate_agent(
            agent,
            num_games=num_games,
            seed=rng.randint(0, 2**32 - 1),
            opponent=opponent
        )

        results.append(result)

    # Find the best agent
    best_index = max(
        range(len(results)),
        key=lambda i: results[i]["fitness"]
    )

    best_agent = population[best_index]

    # Calculate average fitness
    average_fitness = sum(
        result["fitness"] for result in results
    ) / len(results)

    return {
        "results": results,
        "best_agent": best_agent,
        "best_fitness": results[best_index]["fitness"],
        "average_fitness": average_fitness,
        "best_index": best_index
    }





def run_evolution(
    population_size=20,
    num_generations=30,
    num_games=20,
    seed=42,
    mutation_rate=0.1,
    sigma=0.2,
):
    if population_size < 20:
        raise ValueError("Population size must be at least 20")

    if num_generations < 30:
        raise ValueError("Number of generations must be at least 30")

    if num_games < 20:
        raise ValueError("Number of evaluation games must be at least 20")

    rng = random.Random(seed)

    # Create the initial population
    population = create_population(
        size=population_size,
        seed=rng.randint(0, 2**32 - 1),
    )

    # One fixed opponent for the entire run
    fixed_opponent = RandomAgent(
        seed=rng.randint(0, 2**32 - 1)
    )

    history = []

    first_best_genome = None
    final_best_genome = None

    for generation in range(num_generations):

        # Evaluate the current population
        evaluation = evaluate_population(
            population=population,
            opponent=fixed_opponent,
            num_games=num_games,
            seed=rng.randint(0, 2**32 - 1),
        )

        best_agent = evaluation["best_agent"]
        best_fitness = evaluation["best_fitness"]
        average_fitness = evaluation["average_fitness"]

        # Save the first generation's best genome
        if generation == 0:
            first_best_genome = best_agent.genome.copy()

        # Save the current generation's best genome
        final_best_genome = best_agent.genome.copy()

        # Record generation statistics
        generation_result = {
            "generation": generation + 1,
            "best_fitness": best_fitness,
            "average_fitness": average_fitness,
            "best_genome": best_agent.genome.copy(),
        }

        history.append(generation_result)

        print(
            f"Generation {generation + 1}/{num_generations} | "
            f"Best Fitness: {best_fitness:.3f} | "
            f"Average Fitness: {average_fitness:.3f}"
        )

        # Create the next generation
        if generation < num_generations - 1:
            population = create_next_generation(
                population=population,
                population_size=population_size,
                seed=rng.randint(0, 2**32 - 1),
                elite_agent=best_agent,
                mutation_rate=mutation_rate,
                sigma=sigma,
            )

    return {
        "history": history,
        "first_best_genome": first_best_genome,
        "final_best_genome": final_best_genome,
        "final_population": population,
        "seed": seed,
    }
