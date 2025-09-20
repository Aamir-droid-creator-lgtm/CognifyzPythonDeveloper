#Task: Fibonacci sequense

def fibonacci_sequence(n):
    a, b = 0, 1
    sequence = []

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

#Taking input from user
try:
    terms = int(input("Enter the number of fibonacci terms:"))

    if terms <=0:
        print("Please enter a positive number.")
    else:
        result = fibonacci_sequence(terms)
        print("Fibonacci sequence:")
        print(" -> ".join(map(str, result)))
except ValueError:
    print("Invalid input. Please enter an integer.")