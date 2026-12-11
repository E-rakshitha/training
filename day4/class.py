# OOPs
# -------
# class
# object
# methods
# inheritance

# class - type
# attributes


# python user defined class is mutable
#                             ---------
# using className - we can access class attributes
# Example:
class MyClass:
  attr1 = " Ella"
  attr2 = "Rakshi"
  attr3 = 57

print(MyClass.attr1)
print(MyClass.attr2)
print(type(MyClass.attr1))
print(type(MyClass))
print(MyClass.attr3, (MyClass.attr2))
MyClass.attr1 = "Ellakonda"
print(MyClass.attr1)
MyClass.attr4 = "New Attribute"
print(MyClass.attr4)

del MyClass.attr4
