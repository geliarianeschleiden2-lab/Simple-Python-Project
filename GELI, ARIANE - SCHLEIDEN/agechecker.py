def check_age_category(age):
    try:
        # Convert input to an integer

        age = int(age)

        # Check for invalid negative age
        if age < 0:
            return "Invalid: Age cannot be negative."
        
        # Age category conditions
        elif age <= 1:
            return "Infant"
        elif age <= 12:
            return "Child"
        elif age <= 19:
            return "Teen"
        elif age <= 64:
            return "Adult"
        else:
            return "Senior"
        
        # Handles cases where input cannot be converted to an integer
    except ValueError:
        return "Invalid: Please enter a valid number."

# Interactive loop to allow multiple age checks
while True:
    user_input = input("Enter age (or 'quit' to exit): ")
    if user_input.lower() == 'quit':
        break
    print(f"Category: {check_age_category(user_input)}")