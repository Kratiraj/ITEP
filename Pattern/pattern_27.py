# *
# **
# ****
# ********
# ****************


n = int(input("Enter the value:"))

stars = 1

for i in range(1, n + 1):

    for j in range(stars):
        print("*", end="")

    print()

    stars = stars * 2



