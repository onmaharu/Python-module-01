#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        total = self.height + 0.8
        self.height = round(total, 1)

    def ages(self) -> None:
        self.age += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    plant = Plant("Rose", 25.0, 30)
    plant.show()
    to = 0.0
    for o in range(1, 8):
        print(f"=== Day {o} ===")
        plant.grow()
        plant.ages()
        plant.show()
        to += 0.8
        to = round(to, 1)
    print(f"Growth this week: {to}cm")
