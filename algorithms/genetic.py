import random


class GeneticAlgorithm:

    def __init__(self, population_size=10):

        self.population_size = population_size

    def create_schedule(self):

        return [random.randint(1, 6) for _ in range(7)]

    def fitness(self, chromosome):

        total_hours = sum(chromosome)

        consistency_bonus = 0

        for value in chromosome:

            if 2 <= value <= 5:
                consistency_bonus += 2

        burnout_penalty = 0

        for value in chromosome:

            if value >= 6:
                burnout_penalty += 3

        score = total_hours + consistency_bonus - burnout_penalty

        return score

    def crossover(self, parent1, parent2):

        point = random.randint(1, 5)

        child = parent1[:point] + parent2[point:]

        return child

    def mutate(self, chromosome):

        index = random.randint(0, 6)

        chromosome[index] = random.randint(1, 6)

        return chromosome

    def run(self, generations=30):

        population = [
            self.create_schedule()
            for _ in range(self.population_size)
        ]

        for _ in range(generations):

            population = sorted(
                population,
                key=self.fitness,
                reverse=True
            )

            next_generation = population[:2]

            while len(next_generation) < self.population_size:

                parent1 = random.choice(population[:5])
                parent2 = random.choice(population[:5])

                child = self.crossover(parent1, parent2)

                if random.random() < 0.2:
                    child = self.mutate(child)

                next_generation.append(child)

            population = next_generation

        best = max(population, key=self.fitness)

        return best
