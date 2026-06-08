from datetime import date

class Person:
    def __init__(self, name, birth_year, birth_month, birth_day):
        self.name = name
        self.dob = date(birth_year, birth_month, birth_day)

    def calculate_age(self):
        today = date.today()
        age = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age -= 1

        return age

p = Person("Alice", 2000, 5, 25)
print(p.name, "is", p.calculate_age(), "years old.")