#3-m
class Teacher:
    def __init__(self, fullname, salary):
        self.fullname = fullname
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if 300 <= new_salary:
            self.__salary = new_salary
        else:
            print("Other")

t1 = Teacher("John", "1200")

print(t1.fullname)
print(t1.get_salary())

t1.set_salary(88)
print(t1.get_salary())

t1.set_salary(99)
print(t1.get_salary())
