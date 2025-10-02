n = 7

for i in range(1, n + 1):
    
    for j in range(1, n + 1):

        condition = (j == 1) or (j == i) or (j == i - 1) or (j == i - 2) or (j == i - 3) or (j == i - 4) or (j == i - 5)

        if condition:
            print(" 0", end="")
        else:
            print("  ", end="")  

    print()
