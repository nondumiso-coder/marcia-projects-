try:
    # Code that may raise an exception
    x = 5 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError:
    print("Invalid data type!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print("No exceptions occurred.")
finally:
    print("This code will always execute.")