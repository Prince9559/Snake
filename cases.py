x = int(input("Enter the Number: "))

match x:
    case 0:
        print("X is zero")

    case 4:
        print("X is 4")

    case _ if x != 90:
        print(x, "is Not 90")

    case _ if x != 80:
        print(x, "is not 80")

    case _:
        print(x)
