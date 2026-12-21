class Student: 
    def __init__(self, name, house, patronus=None):
        self.name = name
        self.house = house
        # self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"


    """
    def charm(self):
        if self.patronus is None:
            return "/"

        match self.patronus:
            case "Stag":
                return "😈"
            case "Otter":
                return "🦦"
            case "Jack Russell terrier":
                return "🐶"
            case _:
                return "/"
    """

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("Missing name")

    # Getter
    @property
    def house(self):
        return self._house

    # Setter
    @house.setter
    def house(self, house):
        if house not in {"Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"}:
            raise ValueError("Invalid house")
        self._house = house



def main():
    student = get_student()
    print(student)
    # print(student.charm())

def get_student():
    try: 
        name = input("Name: ").strip()
        house = input("House: ").strip()
        # patronus = input("Patronus: ")
    except (ValueError):
        ...
    return Student(name, house)


if __name__ == "__main__":
    main()