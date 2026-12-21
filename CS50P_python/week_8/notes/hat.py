import random

class Hat:

    
    houses = ["Gryffindor", "Hupplepuff", "Ravenclaw", "Slytherin"]

    @classmethod
    def sort(cls, name):
        house = random.choice(cls.houses)
        print(name, "is in", house)

Hat.sort("Harry")