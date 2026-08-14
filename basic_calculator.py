first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

addition = first_number + second_number
subtraction = first_number - second_number
division = round(first_number / second_number, 2)
multiplication = first_number * second_number

addition = "addition = " + str(addition)
subtraction = "subtraction = " + str(subtraction)
division = "division = " + str(division)
multiplication = "multiplication = " + str(multiplication)

print("\n")
print(addition)
print(subtraction)
print(division)
print(multiplication)
