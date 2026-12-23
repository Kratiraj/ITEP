n = int(input("Value Is : "))

for i in range(1, n + 1):

    # Left spaces
    for j in range(i - 1):
        print(" ", end=" ")

    # Numbers
    for j in range(1, n - i + 2):

        if i == 1:
            print(j, end=" ")

        elif j == 1:
            print(1, end=" ")

        elif j == n - i + 1:
            print(j, end=" ")

        else:
            print(" ", end=" ")

    print()