from person import Person

class Employee(Person):
    def __init__(self,name, age, company, salary):
        super().__init__(name, age)
        self.company = company
        self.salary = salary

    def print_person(self):
        super().print_person()
        print(f"salary: {self.salary}, company: {self.company}")

