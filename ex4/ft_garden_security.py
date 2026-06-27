#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self._bol = True
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, ", end="")
        print(f"{self._age} days old")

    def set_height(self, height) -> None:
        if (height < 0):
            print(f"\n{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            if not self._bol:
                print(f"\nHeight updated: {self._height}cm")

    def set_age(self, age) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            if not self._bol:
                print(f"Age updated: {self._age} days")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    plant._bol = False
    print("Plant created: ", end="")
    plant.show()
    plant.set_height(25)
    plant.set_age(30)
    plant.get_height()
    plant.get_age()
    plant.set_height(-25)
    plant.set_age(-30)
    plant.get_height()
    plant.get_age()
    print("\nCurrent state: ", end="")
    plant.show()
