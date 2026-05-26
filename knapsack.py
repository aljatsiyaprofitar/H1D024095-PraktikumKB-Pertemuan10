import random

profits = [10, 40, 30, 50, 35]
weights = [5, 4, 6, 3, 7]
capacity = 15

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1

def fitness(chromosome):
    total_profit = 0
    total_weight = 0

    for i in range(len(chromosome)):
        if chromosome[i] == 1:
            total_profit += profits[i]
            total_weight += weights[i]

    if total_weight > capacity:
        return 0

    return total_profit

def create_population():
    population = []

    for _ in range(POP_SIZE):
        chromosome = [random.randint(0, 1) for _ in range(len(profits))]
        population.append(chromosome)

    return population

def selection(population):
    fitness_values = [fitness(ch) for ch in population]
    total_fitness = sum(fitness_values)

    if total_fitness == 0:
        return random.choice(population)

    pick = random.uniform(0, total_fitness)
    current = 0

    for chromosome, fit in zip(population, fitness_values):
        current += fit
        if current >= pick:
            return chromosome

def crossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2

def mutation(chromosome):
    if random.random() < MUTATION_RATE:
        i = random.randint(0, len(chromosome)-1)
        j = random.randint(0, len(chromosome)-1)

        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]

    return chromosome

population = create_population()

best_solution = None
best_fitness = 0

for generation in range(GENERATIONS):

    new_population = []

    while len(new_population) < POP_SIZE:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)
        new_population.append(child2)

    population = new_population[:POP_SIZE]

    for chromosome in population:
        fit = fitness(chromosome)

        if fit > best_fitness:
            best_fitness = fit
            best_solution = chromosome

print("Solusi Terbaik :", best_solution)
print("Keuntungan Maksimum :", best_fitness)

total_weight = 0
print("\nBarang yang dipilih:")

for i in range(len(best_solution)):
    if best_solution[i] == 1:
        print(f"Barang{i+1}")
        total_weight += weights[i]

print("Total Ukuran :", total_weight)