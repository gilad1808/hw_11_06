from animal import Animal


class Fish(Animal):
    def __init__(self, name, age, gender, weight, species, fin_count, scale_color):
        super().__init__(name, age, gender, weight)
        self.fin_count = fin_count
        self.scale_color = scale_color
        self.species = species

    def print_animal(self):
        print(f"name: {self.name}")
        print(f"age: {self.age}")
        print(f"gender: {self.gender}")
        print(f"weight: {self.weight}")
        print(f"fin_count: {self.fin_count}")
        print(f"scale_color: {self.scale_color}")
        print(f"species: {self.species}")

    def move(self):
        print("swim")

    def make_sound(self):
        super().make_sound()
