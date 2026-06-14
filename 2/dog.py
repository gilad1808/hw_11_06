from animal import Animal

class Dog(Animal):
    def __init__(self, name, age, gender, weight, breed, tail_length, bark_volume):
        super().__init__(name, age, gender, weight)
        self.breed = breed
        self.tail_length = tail_length
        self.bark_volume = bark_volume

    def print_animal(self):
        print(f"name: {self.name}")
        print(f"age: {self.age}")
        print(f"gender: {self.gender}")
        print(f"weight: {self.weight}")
        print(f"breed: {self.breed}")
        print(f"tail_length: {self.tail_length}")
        print(f"bark_volume: {self.bark_volume}")

    def make_sound(self):
        print(f"woof, bark volume: {self.bark_volume}")

    def move(self):
        print("walk")



