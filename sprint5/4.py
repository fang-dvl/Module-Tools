from datetime import date

class Person:
    def __init__(self, name: str, date_of_birth: date, preferred_operating_system: str):
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_operating_system = preferred_operating_system

    def age(self) -> int:
        today = date.today()
        return today.year - self.date_of_birth.year 

    def is_adult(self) -> bool:
        return self.age() >= 18

imran = Person("Imran", date(2000, 1, 1), "Ubuntu")
print(imran.is_adult())