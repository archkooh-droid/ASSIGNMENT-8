class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current = bottom

    def go_to_floor(self, target):
        if target < self.bottom or target > self.top:
            print("Invalid floor!")
            return
        while self.current < target:
            self.current += 1
            print(f"Elevator now at floor {self.current}")
        while self.current > target:
            self.current -= 1
            print(f"Elevator now at floor {self.current}")


class Building:
    def __init__(self, bottom, top, count):
        self.bottom = bottom
        self.top = top
        self.elevators = [Elevator(bottom, top) for _ in range(count)]

    def run_elevator(self, number, floor):
        print(f"\nElevator {number} moving to floor {floor}")
        self.elevators[number - 1].go_to_floor(floor)

    def fire_alarm(self):
        print("\n Fire alarm! All elevators go to bottom floor!")
        for i, e in enumerate(self.elevators, 1):
            print(f"\nElevator {i} returning down:")
            e.go_to_floor(self.bottom)


# --- main program ---
b = Building(1, 10, 3)
b.run_elevator(1, 6)
b.run_elevator(2, 8)
b.fire_alarm()