import numpy as np
import random

# --- 1. Define the Problem: Cities and Distances ---
def create_distance_matrix(cities):
    """Creates a matrix of distances between cities."""
    num_cities = len(cities)
    matrix = np.zeros((num_cities, num_cities))
    for i in range(num_cities):
        for j in range(num_cities):
            if i != j:
                # Calculate Euclidean distance
                matrix[i, j] = np.sqrt((cities[i][0] - cities[j][0])**2 + (cities[i][1] - cities[j][1])**2)
    return matrix

# --- 2. Genetic Algorithm Components ---
def create_initial_population(city_list, population_size):
    """Creates an initial population of random paths."""
    population = []
    for _ in range(population_size):
        path = random.sample(city_list, len(city_list))
        population.append(path)
    return population

def calculate_path_distance(path, distance_matrix):
    """Calculates the total distance of a single path."""
    total_distance = 0
    for i in range(len(path)):
        # Add distance from current city to the next city
        from_city = path[i]
        to_city = path[(i + 1) % len(path)] # Use modulo for wrapping back to the start
        total_distance += distance_matrix[from_city, to_city]
    return total_distance

def calculate_fitness(population, distance_matrix):
    """Calculates the fitness of each path in the population."""
    fitness_scores = []
    for path in population:
        distance = calculate_path_distance(path, distance_matrix)
        # Fitness is the inverse of distance; shorter paths have higher fitness
        fitness_scores.append(1 / distance)
    return np.array(fitness_scores)

def selection(population, fitness_scores, num_parents):
    """Selects the fittest individuals to be parents (Tournament Selection)."""
    parents = []
    for _ in range(num_parents):
        # Select random individuals for the tournament
        tournament_indices = np.random.choice(len(population), size=5)
        tournament_fitness = fitness_scores[tournament_indices]
        # The winner is the one with the highest fitness
        winner_index = tournament_indices[np.argmax(tournament_fitness)]
        parents.append(population[winner_index])
    return parents

def crossover(parent1, parent2):
    """Creates a child path from two parents using Ordered Crossover."""
    child = [None] * len(parent1)
    start, end = sorted(random.sample(range(len(parent1)), 2))
    
    # Copy the slice from parent1 to the child
    child[start:end+1] = parent1[start:end+1]
    
    # Fill the remaining slots with cities from parent2
    parent2_ptr = 0
    for i in range(len(child)):
        if child[i] is None:
            while parent2[parent2_ptr] in child:
                parent2_ptr += 1
            child[i] = parent2[parent2_ptr]
            
    return child

def mutation(path, mutation_rate):
    """Randomly swaps two cities in a path."""
    for i in range(len(path)):
        if random.random() < mutation_rate:
            j = random.randint(0, len(path) - 1)
            path[i], path[j] = path[j], path[i] # Swap cities
    return path

# --- 3. Main Genetic Algorithm Function ---
def genetic_algorithm_tsp(cities, population_size, num_generations, mutation_rate):
    """Solves the TSP using a Genetic Algorithm."""
    num_cities = len(cities)
    city_indices = list(range(num_cities))
    distance_matrix = create_distance_matrix(cities)

    # Create the initial population
    population = create_initial_population(city_indices, population_size)
    
    best_distance_ever = float('inf')
    best_path_ever = None

    print("Evolving the best path... 🗺️")
    # Main evolution loop
    for generation in range(num_generations):
        fitness_scores = calculate_fitness(population, distance_matrix)
        
        # Selection
        parents = selection(population, fitness_scores, population_size)
        
        # Crossover and Mutation to create the next generation
        next_population = []
        for i in range(0, len(parents), 2):
            parent1 = parents[i]
            parent2 = parents[i + 1]
            child1 = crossover(parent1, parent2)
            child2 = crossover(parent2, parent1)
            next_population.append(mutation(child1, mutation_rate))
            next_population.append(mutation(child2, mutation_rate))
        
        population = next_population

        # Check the best path in the current generation
        current_best_idx = np.argmax(fitness_scores)
        current_best_distance = 1 / fitness_scores[current_best_idx]

        if current_best_distance < best_distance_ever:
            best_distance_ever = current_best_distance
            best_path_ever = population[current_best_idx]
            print(f"Generation {generation+1}: New best distance = {best_distance_ever:.2f}")

    # Return the best path found across all generations
    # Complete the loop
    best_path_ever.append(best_path_ever[0])
    return best_path_ever, best_distance_ever

# --- Main Program Execution ---
if __name__ == "__main__":
    # Define city coordinates (x, y)
    CITIES = np.array([
        [60, 200], [180, 200], [80, 180], [140, 180], [20, 160],
        [100, 160], [200, 160], [140, 140], [40, 120], [100, 120]
    ])

    # GA parameters
    POPULATION_SIZE = 100
    NUM_GENERATIONS = 500
    MUTATION_RATE = 0.01

    # Solve the problem
    best_path, min_distance = genetic_algorithm_tsp(CITIES, POPULATION_SIZE, NUM_GENERATIONS, MUTATION_RATE)

    # Print the final result
    print("\n" + "="*40)
    print("      TSP Solution using Genetic Algorithm      ")
    print("="*40)
    print(f"Best Path Found: {' -> '.join(map(str, best_path))}")
    print(f"Total Distance: {min_distance:.2f}")
    print("="*40)