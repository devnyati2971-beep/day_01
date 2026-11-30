# we can store a function inside a variable and call it using that variable name
def greet():
    print("Hello, World!")
message = greet
# message()

add = lambda x, y: x + y
result = add(5, 3)
# print(result)

# we can use map to apply a function to each item in the list
number = [1, 2, 3, 4, 5]
squared = map(lambda x: x ** 2, number)
# print(list(squared))

# we can use filter to filter out items from a list based on a condition
even_numbers = filter(lambda x: x % 2 == 0, number)
# print(list(even_numbers))


