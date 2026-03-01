user_input = float(input("Enter a number: "))
decimal_number = int(user_input)
binary_result = ""
original = decimal_number

while decimal_number > 0:
    remainder = decimal_number % 2
    binary_result = str(remainder) + binary_result
    decimal_number = decimal_number // 2

if original == 0:
    print("The binary version is: 0")
else:
    print("The binary version of", original, "is", binary_result)