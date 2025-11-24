class MonkeyBananaProblem:
    """
    This class represents the state and actions for the Monkey and Banana problem.
    """

    def __init__(self, monkey_start_pos, box_start_pos, bananas_pos):
        """
        Initializes the state of the problem.
        
        :param monkey_start_pos: Initial horizontal position of the monkey.
        :param box_start_pos: Initial horizontal position of the box.
        :param bananas_pos: Horizontal position of the bananas.
        """
        # --- State Representation ---
        self.monkey_pos = monkey_start_pos
        self.box_pos = box_start_pos
        self.bananas_pos = bananas_pos
        
        # Monkey can be 'on_floor' or 'on_box'
        self.monkey_vertical_pos = 'on_floor'
        
        # Boolean flag to check if the monkey has the bananas
        self.has_bananas = False
        
        print("--- Initial State ---")
        self.print_state()
        print("-" * 25)

    def print_state(self):
        """Prints the current state of the problem."""
        print(f"Monkey is at: {self.monkey_pos}")
        print(f"Box is at: {self.box_pos}")
        print(f"Monkey is on the: {self.monkey_vertical_pos}")
        print(f"Monkey has bananas: {'Yes' if self.has_bananas else 'No'}")

    def walk(self, to_pos):
        """
        Action: Monkey walks from one position to another.
        Precondition: Monkey must be on the floor.
        """
        if self.monkey_vertical_pos == 'on_floor':
            print(f"\nAction: Monkey walks from {self.monkey_pos} to {to_pos}")
            self.monkey_pos = to_pos
            self.print_state()
        else:
            print("Monkey cannot walk while on the box.")

    def push_box(self, to_pos):
        """
        Action: Monkey pushes the box.
        Precondition: Monkey must be at the same position as the box and on the floor.
        """
        if self.monkey_vertical_pos != 'on_floor':
            print("\n[FAIL] Monkey cannot push. Monkey is not on the floor.")
            return
        if self.monkey_pos != self.box_pos:
            print(f"\n[FAIL] Monkey cannot push. Monkey at {self.monkey_pos} must be at the box's location {self.box_pos}.")
            return

        print(f"\nAction: Monkey pushes the box from {self.box_pos} to {to_pos}")
        self.monkey_pos = to_pos
        self.box_pos = to_pos
        self.print_state()

    def climb_box(self):
        """
        Action: Monkey climbs onto the box.
        Precondition: Monkey must be at the same position as the box.
        """
        if self.monkey_pos != self.box_pos:
            print(f"\n[FAIL] Monkey cannot climb. Monkey at {self.monkey_pos} must be at the box's location {self.box_pos}.")
            return

        print("\nAction: Monkey climbs onto the box")
        self.monkey_vertical_pos = 'on_box'
        self.print_state()

    def grasp_bananas(self):
        """
        Action: Monkey grasps the bananas.
        Precondition: Monkey must be on the box and under the bananas.
        """
        if (self.monkey_vertical_pos == 'on_box' and 
            self.monkey_pos == self.bananas_pos):
            print("\nAction: Monkey grasps the bananas!")
            self.has_bananas = True
            self.print_state()
        else:
            if self.monkey_vertical_pos != 'on_box':
                print("\n[FAIL] Monkey cannot grasp. Monkey must be on the box.")
            elif self.monkey_pos != self.bananas_pos:
                print(f"\n[FAIL] Monkey cannot grasp. Monkey at {self.monkey_pos} must be under the bananas at {self.bananas_pos}.")

    def solve(self):
        """
        Executes the hardcoded sequence of actions to solve the problem.
        """
        # Goal 1: Get to the box.
        if self.monkey_pos != self.box_pos:
            self.walk(self.box_pos)
        
        # Goal 2: Move the box under the bananas.
        # This requires the monkey to be at the box's new location.
        if self.box_pos != self.bananas_pos:
            self.push_box(self.bananas_pos)
        
        # Goal 3: Climb the box.
        if self.monkey_vertical_pos != 'on_box':
            self.climb_box()
        
        # Goal 4: Grasp the bananas.
        if not self.has_bananas:
            self.grasp_bananas()

        # Final check
        print("-" * 25)
        if self.has_bananas:
            print("\nGoal Reached: The monkey got the bananas! 🎉")
        else:
            print("\nGoal Not Reached: The monkey could not get the bananas.")

# --- Main Program ---
if __name__ == "__main__":
    # Define the initial positions
    # Let's say: Monkey starts at 'A', Box is at 'B', Bananas are at 'C'
    problem_state = MonkeyBananaProblem(
        monkey_start_pos='A', 
        box_start_pos='B', 
        bananas_pos='C'
    )
    
    # Run the built-in solution
    problem_state.solve()
