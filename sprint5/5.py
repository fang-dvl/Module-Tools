from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Person:
    name: str
    date_of_birth: date
    preferred_operating_system: str

    def is_adult(self) -> bool:
        today = date.today()
        return (today.year - self.date_of_birth.year)>=18

imran = Person("Imran", date(2000, 1, 1), "Ubuntu") 
print(imran.is_adult())