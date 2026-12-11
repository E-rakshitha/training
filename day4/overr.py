#method overriding
class Parent:
    def show(self):
        print("This is the Parent class")

class Child(Parent):
    def show(self):
        super().show()
        print("This is the Child class")

c = Child()
c.show()

#init method with super keyword
class ParentInit:
    def __init__(self, name):
        self.name = name
        print(f"Parent: {self.name} initialized")

class ChildInit(ParentInit):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        print(f"Child: {self.name}, Age: {self.age} initialized")

c_init = ChildInit("Alice", 10)  
 

#method overriding with init method
class ParentOverrideInit:
    def __init__(self, name):
        self.name = name
        print(f"ParentOverrideInit: {self.name} initialized")

class ChildOverrideInit(ParentOverrideInit):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        print(f"ChildOverrideInit: {self.name}, Age: {self.age} initialized")

c_override_init = ChildOverrideInit("Bob", 12)