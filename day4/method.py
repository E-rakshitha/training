#method initilization and method2 display example
class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        return self.name, self.age

s1 = student('Charlie', 22)
s2 = student("Diana", 23)
print(s1.display())  # ('Charlie', 22)
print(s2.display())  # ('Diana', 23)