
num = int(input("Enter a number: "))

odd_numbers = [x for x in range(num) if x % 2 != 0]

odd_squares = [x**2 for x in odd_numbers]

print("Odd numbers:", odd_numbers)
print("Squares of odd numbers:", odd_squares)

fruits = ['apple', 'banana', 'cherry', 'date']

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Capitalized fruits:", capitalized_fruits)