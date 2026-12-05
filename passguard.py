import getpass

# Check password length
def check_length(password):
    if len(password) >= 12:
        return 2
    elif len(password) >= 8:
        return 1
    else:
        return 0

# Check lowercase letters
def has_lowercase(password):
    return any(c.islower() for c in password)

# Check uppercase letters
def has_uppercase(password):
    return any(c.isupper() for c in password)

# Check numbers
def has_digit(password):
    return any(c.isdigit() for c in password)

# Check special characters
def has_symbol(password):
    return any(not c.isalnum() for c in password)

# Main program
def main():   
    password = getpass.getpass("Enter password: ")

    score = check_length(password)
    suggestions = []

    if not has_lowercase(password):
        suggestions.append("Add lowercase letters.")
    else:
        score += 1
        
    if not has_uppercase(password):
        suggestions.append("Add uppercase letters.")
    else:
        score += 1
    
    if not has_digit(password):
        suggestions.append("Add numbers.")
    else:
        score += 1
    
    if not has_symbol(password):
        suggestions.append("Add special characters.")
    else:
        score += 1
        
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"
    
    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 6")
    
    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nYour password meets all requirements!")

if __name__ == "__main__":
    main()
