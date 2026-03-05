def greet(name):
    print(f"Hello, {name}!")


full_name = greet(input("Enter your name: "))


def square(number):
    return number * number


square_of_5 = square(5)
print(square_of_5)


def increment(number, by=1):
    return number + by


incremented_value = increment(5)
print(incremented_value)



def multiply(*numbers):
    for number in numbers:
        print(number)
