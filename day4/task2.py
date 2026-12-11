#_init_ is used for initialization of object attributes
#__del__ is used for destructor method to clean up resources when an object is deleted

class student:
    def __init__(self):
        print("Rakshitha")
    def __del__(self):
        print("BYEE")
        del(self)
obj = student()
del(obj)

