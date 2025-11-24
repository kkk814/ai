class AOStar:
    def __init__(self, graph, heuristic, start_node):
        """
        Initializes the algorithm with the graph, heuristic values, and start node.
        
        :param graph: A dictionary representing the AND-OR graph.
        :param heuristic: A dictionary of heuristic costs for each node.
        :param start_node: The starting node of the graph.
        """
        self.graph = graph
        self.h = heuristic
        self.start_node = start_node
        self.solution_graph = {}

    def get_neighbors(self, node):
        """Returns the neighbors of a given node from the graph."""
        return self.graph.get(node, [])

    def print_solution(self):
        """Prints the final solution path and its cost."""
        print(f"\nFinal solution graph: {self.solution_graph}")
        print("----------------------------------------------------")
        print(f"Optimal cost from '{self.start_node}' is: {self.h[self.start_node]}")
        print("----------------------------------------------------")
        
        path = []
        # We use a list as a stack to traverse the solution graph
        nodes_to_visit = [self.start_node]
        
        while nodes_to_visit:
            current_node = nodes_to_visit.pop(0) # FIFO for path order
            path.append(current_node)
            
            # If the current node is in our solution, add its children to the visit list
            if current_node in self.solution_graph:
                for child in self.solution_graph[current_node]:
                    nodes_to_visit.append(child)

        print(f"Optimal path: {' -> '.join(path)}")

    def compute_min_cost_child_nodes(self, node):
        """
        Computes the minimum cost of the children of a given node.
        This function is the core of the AO* algorithm.
        """
        min_cost = float('inf')
        best_option = None
        
        # self.graph[node] is a list of AND-groups: e.g., [['B'], ['C', 'D']]
        for option in self.get_neighbors(node):
            # Cost of an AND-group is the sum of children heuristics + edge costs
            cost = 0
            for child, weight in option.items():
                cost += self.h.get(child, 0) + weight
            
            if cost < min_cost:
                min_cost = cost
                best_option = list(option.keys())
                
        return min_cost, best_option

    def solve(self):
        """
        The main iterative loop for the AO* algorithm.
        It traces the best path, expands a node, and propagates cost updates.
        """
        visited = set()
        
        # Loop until the start node's heuristic converges (no more changes)
        while True:
            # Step 1: Find the current best path from the start node
            current_node = self.start_node
            path = [current_node]
            
            # Trace down the current solution graph
            while current_node in self.solution_graph:
                best_child = self.solution_graph[current_node][0]
                current_node = best_child
                path.append(current_node)
            
            # The last node in the path is the one to expand/evaluate
            leaf_node = path[-1]

            # Step 2: "Expand" the leaf node and compute its cost
            cost, child_nodes = self.compute_min_cost_child_nodes(leaf_node)

            # If the leaf node has no children, its cost is its heuristic
            if child_nodes is None:
                cost = self.h.get(leaf_node, 0)

            # Update the heuristic and solution for the leaf node
            self.h[leaf_node] = cost
            self.solution_graph[leaf_node] = child_nodes
            
            # Mark the node as "solved" or processed for this iteration
            visited.add(leaf_node)

            # Step 3: Propagate the cost updates back up the path
            # Reverse the path to go from leaf to start
            for node in reversed(path):
                old_cost = self.h.get(node, float('inf'))
                new_cost, new_path = self.compute_min_cost_child_nodes(node)
                
                if new_cost != old_cost:
                    self.h[node] = new_cost
                    self.solution_graph[node] = new_path
            
            # Check for convergence: if the start node is solved (no path from it)
            # or if all nodes in the current path have been visited (stabilized)
            if self.start_node in visited and all(n in visited for n in path):
                break

# --- Main Program ---
if __name__ == "__main__":
    # Heuristic values for each node
    heuristic = {'A': 10, 'B': 5, 'C': 3, 'D': 4, 'E': 1, 'F': 1, 'G1': 0, 'G2': 0}
    
    # Graph representation: Node -> List of AND-groups
    # An AND-group is a dictionary: {child: edge_cost}
    graph = {
        'A': [{'B': 1}, {'C': 1, 'D': 1}],  # A is an OR node (go to B OR go to C and D)
        'B': [{'E': 1, 'F': 1}],            # B is an AND node
        'C': [{'G1': 1}, {'G2': 1}],        # C is an OR node
        'D': [{'G1': 1}]                     # D has one option
    }

    start_node = 'A'
    
    # Create an instance of the algorithm and solve the problem
    ao_star_solver = AOStar(graph, heuristic, start_node)
    ao_star_solver.solve()
    ao_star_solver.print_solution()