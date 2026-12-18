n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    stack = []

    for i in range(1, n + 1):
        stack.append(i)

    print("Forward Stack: ", stack)

    factorial = 1

    print("Elements popped: ", end="")
    while stack:
        element = stack.pop()
        print(element, end=" ")
        factorial *= element

    print("\nForward Stack Factorial = ", factorial)