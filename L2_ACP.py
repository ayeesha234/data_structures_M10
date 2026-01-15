# Program to calculate and print the time complexity 

def myfunction(n):
    # First loop runs n+1 times
    for i in range(0, n+1):
        print("First Loop")

    # Second loop doubles j each time (log n)
    j = 1
    while j <= n+1:
        print("Second Loop", j)
        j = j * 2

    # Third loop runs fixed number of times (constant)
    for i in range(0, 100):
        print("Third Loop")


# ---- Time Complexity Analysis ----
print("\nTime Complexity Analysis:")
print("First loop runs O(n) times")
print("Second loop runs O(log n) times")
print("Third loop runs O(1) times")

print("\nOverall Time Complexity:")
print("O(n) + O(log n) + O(1)")
print("Dominant term is O(n)")

print("\nFinal Time Complexity of the program is: O(n)")
