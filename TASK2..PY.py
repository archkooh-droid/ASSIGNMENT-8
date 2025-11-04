class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current = bottom

    def go_to_floor(self, target):
        print(f"\nElevator going to floor {target}...")
        if target < self.bottom or target > self.top:
            print("Invalid floor!")
        else:
            while self.current < target:
                self.current += 1
                print(f"Elevator at floor {self.current}")
            while self.current > target:
                self.current -= 1
                print(f"Elevator at floor {self.current}")
        print("Arrived!\n")


class Building:
    def __init__(self, bottom, top, count):
        self.elevators = [Elevator(bottom, top) for _ in range(count)]
        print(f"Building with {count} elevators created.")

    def run_elevator(self, num, floor):
        print(f"\nRunning elevator {num}...")
        if 1 <= num <= len(self.elevators):
            self.elevators[num - 1].go_to_floor(floor)
        else:
            print("No such elevator!")


# --- Main Program ---
b = Building(1, 10, 2)
b.run_elevator(1, 5)
b.run_elevator(2, 8)
b.run_elevator(1, 1)