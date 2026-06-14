from animal import Animal

class Bird(Animal):
    def __init__(self, name, age, gender, weight, species, wing_span, beak_length):
        super().__init__(name, age, gender, weight)
        self.species = species
        self.wing_span = wing_span
        self.beak_length = beak_length

    def print_animal(self):
        print(f"name: {self.name}")
        print(f"age: {self.age}")
        print(f"gender: {self.gender}")
        print(f"weight: {self.weight}")
        print(f"species: {self.species}")
        print(f"wing_span: {self.wing_span}")
        print(f"beak_length: {self.beak_length}")

    def make_sound(self):
        print("chirp chirp")

    def move(self):
        print("fly")