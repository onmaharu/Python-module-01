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


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self.is_bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self.is_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self):
        print(f"[asking the {self._name} to bloom]")
        super().show()
        print(f"Color: {self._color}")
        print(f"{self._name} is blooming beautifully!\n")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._age += 1


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._diameter = trunk_diameter

    def show(self):
        super().show()
        print(f"Trunk diameter: {self._diameter}cm")

    def produce_shade(self):
        print(f"[asking the {self._name} to produce shade]")
        print(f"Tree {self._name} now produces a shade", end="")
        print(f"of {self._height}cm long", end="")
        print(f"and {self._diameter}cm wide.\n")

    def grow(self) -> None:
        self._height += 0.5

    def age(self) -> None:
        self._age += 1


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, season: str,
                 nutritional_value: int = 0):
        super().__init__(name, height, age)
        self._season = season
        self._nutritional_value = nutritional_value

    def grow(self):
        self._height += 1.4

    def age(self):
        self._age += 1
        self._nutritional_value += 1

    def show(self):
        super().show()
        print(f"Harvest season: {self._season}")
        print(f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    flower = Flower("Rose", 15.0, 10, "red")
    tree = Tree("Oak", 200.0, 365, 5.0)
    vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)
    print("=== Flower")
    flower.show()
    flower.bloom()
    print("=== Tree")
    tree.show()
    tree.produce_shade()
    print("=== Vegetable")
    vegetable.show()
    vegetable = Vegetable("Tomato", 47.0, 30, "April", 20)
    print("[make tomato grow and age for 20 days]")
    vegetable.show()
