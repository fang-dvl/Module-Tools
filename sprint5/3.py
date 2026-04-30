class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system

imran = Person("Imran", 22, "Ubuntu")
print(imran.name)
print(imran.preferred_operating_system)

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)
print(eliza.preferred_operating_system)

def is_adult(person: Person) -> bool:
    return person.age >= 18

print(is_adult(imran))

def print_person_gender(person: Person):
    return person.gender

print(print_person_gender(eliza))