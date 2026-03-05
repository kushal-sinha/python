# print("hello world from app.py")
# print("i am printing a number 10 times: " + "10"*10)
# x = 1
# y = 2
# unit_price = 10

course = "Python language"
length = len(course)
print(length)

print(course[0])
print(course[-1])
print(course[0:3])
print(course[0:])
print(course[:3])
print(course[:])

# i am using / for escape characters and anything after / will be treated as a string and not as a code
course = "Python\nlanguage"
print(course)

first = "Kushal"
last = "Sinha"
# here i am using f-string which is formatted string to concatenate the first and last name and create a full name
full_name = f"{first} {last}"
print(full_name)


course_name = "Python for Beginners"
print("pro gramming" not in course_name)

x = input("enter x: ")
print(type(x))
y = int(x) + 10
print(f"x: {x}, y: {y}")


# using ifelse statement to check if the user is eligible to vote or not
age = int(input("enter your age: "))
message = "eligible to vote" if age >= 18 else "not eligible to vote"
print(message)

high_income = True
good_credit = True
student = False

if high_income and good_credit and not student:
    print("eligible for loan")
else:
    print("not eligible for loan")


output_message = "eligible for loan" if 18 <= age < 65 else "not eligible for loan"
print(output_message)


for number in range(3, 7, 2):
    print("hello world", number)


success = False
for number in range(3):
    print("attempt", number)
    if success:
        print("successful")
        break
else:
    print("attempted 3 times and failed")


# range function is iterable and it generates a sequence of numbers from the start to the end with a step value
for number in range(5):
    print(number)


for x in "kushal":
    print(x)


number = 10
while number > 0:
    print(number)
    number //= 2

command = ""
while command.lower() != "quit":
    command = input(">")
    print("you entered: ", command)

count = 0
user_input = input("enter a number range: ")
for i in range(int(user_input)):
    if i % 2 == 0:
        count += 1
        print(i, "is even")
print(count)
