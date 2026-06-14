from dog import Dog
from bird import Bird
from fish import Fish


dog = Dog(
    "Rex",         # name
    5,             # age
    "Male",        # gender
    28.5,          # weight
    "Labrador",    # breed
    35,            # tail_length
    8              # bark_volume
)

bird = Bird(
    "Rio",         # name
    2,             # age
    "Female",      # gender
    0.8,           # weight
    "Parrot",      # species
    45,            # wing_span
    6              # beak_length
)

fish = Fish(
    "Nemo",        # name
    1,             # age
    "Male",        # gender
    0.3,           # weight
    "Clownfish",   # species
    6,             # fin_count
    "Orange"       # scale_color
)

dog.print_animal()
dog.make_sound()
dog.move()

print("----------------")

bird.print_animal()
bird.make_sound()
bird.move()

print("----------------")

fish.print_animal()
fish.make_sound()
fish.move()


animals = [dog, bird, fish]

for animal in animals:
    animal.make_sound()

for animal in animals:
    animal.move()