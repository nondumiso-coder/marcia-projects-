def check_even_odd():
    while True:
        try:
            number = int(input("enter your number:"))
            if number % 2 == 0:
                print(f"{number} is an even number" )
            else:
                print (f"{number} is an odd number")
            break 
        except ValueError:
            print("Invalid number, enter an interger")
check_even_odd()