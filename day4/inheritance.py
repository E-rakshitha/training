def decorator(function):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = function(*args, **kwargs)
        print("After function call")
        return result

    return wrapper


@decorator
def greet(name):
    print(f"Hello, {name}!")


greet("Alice")
