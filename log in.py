# Define the correct username and password
correct_username = "admin"
correct_password = "password"

# Initialize the attempt counter
attempts = 0

# Maximum attempts allowed
max_attempts = 3

print("Welcome to the login system!")

while attempts < max_attempts:
    # Get user input
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    # Check if the credentials are correct
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        attempts += 1
        remaining_attempts = max_attempts - attempts
        if remaining_attempts > 0:
            print(f"Invalid username or password. You have {remaining_attempts} attempts remaining. Please try again.")
        else:
            print("Invalid username or password. No attempts remaining.")

# Check if the maximum attempts have been reached
if attempts == max_attempts:
    print("Maximum attempts reached. Login successful.")
else:
    print("You are now logged in.") 