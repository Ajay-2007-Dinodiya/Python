# name = "abc"
# print(name.upper())
# print(name.lower())
# print(name.capitalize())
# print(name.title())
# print(name.replace("a","d"))

def outer():
    message = "Hello"   # variable in enclosing scope

    def inner():
        print(message)  # accessing outer variable

    return inner        # returning inner function

my_func = outer()
my_func()