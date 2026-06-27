#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.stat = Plant.Stats()
        self.set_height(height)
        self.set_age(age)

    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def show_stat(self) -> None:
            print(f"Stats: {self._grow_count} grow, {self._age_count} age, "
                  f"{self._show_count} show")

    @staticmethod
    def is_older(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls(name="Unknown plant", height=0.0, age=0)

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        self.stat._show_count += 1

    def grow(self, value: float) -> None:
        self._height += value
        self.stat._grow_count += 1

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = value

    def get_height(self) -> float:
        return self._height

    def age(self, value: int) -> None:
        self._age += value
        self.stat._age_count += 1

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._age = value

    def get_age(self) -> int:
        return self._age


def print_stat(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.stat.show_stat()


class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.bloomed:
            print(f"{self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.bloomed = True
        self.show()
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.shade_count = 0
        self.shade = False

    def counting_shade(self) -> None:
        print(f"{self.shade_count} shade")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        if not self.shade:
            self.shade = True
            self.shade_count += 1
        print(f"Tree {self.name} now produces a shade of {self._height:.1f}cm"
              f" long and {self.trunk_diameter:.1f}cm wide.")


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seed_count = 0
        self.bloomed = False

    def show(self) -> None:
        super().show()

    def bloom(self) -> None:
        self.bloomed = True
        self.show()
        print(f"{self.name} is blooming beautifully!")

    def counting_seeds(self) -> None:
        if not self.bloomed:
            print(f"Seeds: {self.seed_count}")
        else:
            if self.seed_count == 0:
                self.seed_count += 42
            print(f"Seeds: {self.seed_count}")


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older(400)}")

    print("\n=== Flower")
    flower = Flower('Rose', 15, 10, 'red')
    flower.show()
    print_stat(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow(8)
    flower.bloom()
    print_stat(flower)

    print("\n=== Tree")
    tree = Tree('Oak', 200, 365, 5)
    tree.show()
    print_stat(tree)
    tree.counting_shade()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print_stat(tree)
    tree.counting_shade()

    print("\n=== Seed")
    seed = Seed('Sunflower', 80, 45, 'yellow')
    seed.show()
    seed.counting_seeds()
    print("[make sunflower grow, age and bloom]")
    seed.grow(30)
    seed.age(20)
    seed.bloom()
    seed.counting_seeds()
    print_stat(seed)

    print("\n=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    print_stat(unknown)
