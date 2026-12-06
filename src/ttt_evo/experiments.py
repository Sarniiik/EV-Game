
from ttt_evo.evolution import run_evolution


def run_experiments(
    seeds=(42, 123, 2026),
    population_size=20,
    num_generations=30,
    num_games=20,
    mutation_rate=0.1,
    sigma=0.2,
):
    if len(seeds) < 3:
        raise ValueError("At least 3 independent seeds are required")

    if len(set(seeds)) != len(seeds):
        raise ValueError("All seeds must be different")

    all_runs = []

    for run_number, seed in enumerate(seeds, start=1):
        print(f"\n{'=' * 15} RUN {run_number} {'=' * 15}")
        print(f"Random seed: {seed}\n")

        result = run_evolution(
            population_size=population_size,
            num_generations=num_generations,
            num_games=num_games,
            seed=seed,
            mutation_rate=mutation_rate,
            sigma=sigma,
        )

        history = result["history"]

        run_summary = {
            "run": run_number,
            "seed": seed,
            "first_best_fitness": history[0]["best_fitness"],
            "final_best_fitness": history[-1]["best_fitness"],
            "final_average_fitness": history[-1]["average_fitness"],
            "improvement": (
                history[-1]["best_fitness"]
                - history[0]["best_fitness"]
            ),
        }

        result["summary"] = run_summary
        all_runs.append(result)

    print("\n========== EXPERIMENT SUMMARY ==========")

    for result in all_runs:
        summary = result["summary"]

        print(
            f"Run {summary['run']} | "
            f"Seed: {summary['seed']} | "
            f"First: {summary['first_best_fitness']:.3f} | "
            f"Final: {summary['final_best_fitness']:.3f} | "
            f"Improvement: {summary['improvement']:+.3f}"
        )

    return all_runs



import csv


def save_generation_results(all_runs, filename="generation_results.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "run",
            "seed",
            "generation",
            "best_fitness",
            "average_fitness",
        ])

        for run in all_runs:
            for generation in run["history"]:
                writer.writerow([
                    run["summary"]["run"],
                    run["seed"],
                    generation["generation"],
                    generation["best_fitness"],
                    generation["average_fitness"],
                ])


def save_run_summary(all_runs, filename="run_summary.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "run",
            "seed",
            "first_best_fitness",
            "final_best_fitness",
            "final_average_fitness",
            "improvement",
        ])

        for run in all_runs:
            summary = run["summary"]

            writer.writerow([
                summary["run"],
                summary["seed"],
                summary["first_best_fitness"],
                summary["final_best_fitness"],
                summary["final_average_fitness"],
                summary["improvement"],
            ])




from ttt_evo.experiments import run_experiments
from ttt_evo.experiments import save_generation_results, save_run_summary

results = run_experiments()

save_generation_results(results)
save_run_summary(results)