

class Animal:
    def __init__(self, name, age, gender, weight):
        self.name = name
        self.age = age
        self.gender = gender
        self.weight = weight


    def print_animal(self):
        print(f"name: {self.name}, age: {self.age},gender: {self.gender} weight: {self.weight}")

    def make_sound(self):
        print("animal sound")

    def move(self):
        print("move")