import getpass
# Check password length
def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0


# Check lowercase
def check_lowercase(pw):
    return any(c.islower() for c in pw)


# Check uppercase
def check_uppercase(pw):
    return any(c.isupper() for c in pw)


# Check numbers
def check_digits(pw):
    return any(c.isdigit() for c in pw)


# Check symbols
def check_symbols(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)


# Get sample password
password = getpass.getpass("Enter a sample password: ")

# Calculate total score
score = check_length(password)

if check_lowercase(password):
    score += 1

if check_uppercase(password):
    score += 1

if check_digits(password):
    score += 1

if check_symbols(password):
    score += 1

print("Total Password Score:", score, "/ 6")
# Check password strength
if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("Password Strength:", strength)
# Give improvement suggestions
print("\nSuggestions:")

if len(password) < 8:
    print("- Use at least 8 characters.")
elif len(password) < 12:
    print("- Use at least 12 characters for full length points.")

if not check_lowercase(password):
    print("- Add lowercase letters.")

if not check_uppercase(password):
    print("- Add uppercase letters.")

if not check_digits(password):
    print("- Add numbers.")

if not check_symbols(password):
    print("- Add special symbols like @, #, $.")

if score == 6:
    print("Your password meets all the project checks!")