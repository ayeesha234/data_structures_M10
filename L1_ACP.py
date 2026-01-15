# Function 1: Multiply using M iterations
def multiply_using_m(n, m):
    result = 0
    for i in range(m):
        result = result + n
    return result


# Function 2: Multiply using N iterations
def multiply_using_n(n, m):
    result = 0
    for i in range(n):
        result = result + m
    return result


# User input
n = int(input("Enter value of N: "))
m = int(input("Enter value of M: "))

# Function calls
ans1 = multiply_using_m(n, m)
ans2 = multiply_using_n(n, m)

# Output
print("\nMultiplication using M iterations:", ans1)
print("Multiplication using N iterations:", ans2)