numb = int(input("Enter a number: "))
if numb > 1 and numb < 100:
    if numb > 50:
        if numb % 2 == 0:
            print("The number is large and even.")
        else:
            print("The number is large and odd.")
    if numb < 50:
        if numb % 2 == 0:
            print("The number is small and even.")
        else:
            print("The number is small and odd.")