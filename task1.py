class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current = bottom
        print(f"Elevator is now at floor {self.current}.")

    def floor_up(self):
        self.current += 1
        print(f"Elevator moved up to floor {self.current}.")

    def floor_down(self):
        self.current -= 1
        print(f"Elevator moved down to floor {self.current}.")

    def go_to_floor(self, target):
        print(f"\nGoing to floor {target}...")
        if target < self.bottom or target > self.top:
            print("Invalid floor!")
        else:
            while self.current < target:
                self.floor_up()
            while self.current > target:
                self.floor_down()
        print(f"Arrived at floor {self.current}.\n")

h = Elevator(1, 10)
h.go_to_floor(5)
h.go_to_floor(1)
