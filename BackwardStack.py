n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    stack = []

    for i in range(n, 0, -1):
        stack.append(i)

    print("Backward Stack: ", stack)

    factorial = 1

    print("Elements popped: ", end="")
    while stack:
        element = stack.pop()
        print(element, end=" ")
        factorial *= element

    print("\nBackward Stack Factorial = ", factorial)