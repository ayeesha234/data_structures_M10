# Program to convert Binary to Decimal

binary = input("Enter a binary number: ")
decimal = 0
power = 0

# Loop through the binary number from right to left
for digit in reversed(binary):
    decimal = decimal + int(digit) * (2 ** power)
    power = power + 1

print("Decimal value is:", decimal)

