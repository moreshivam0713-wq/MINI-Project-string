# Password Strength Checker

# password = input("Enter a password: ")

# # Check password strength
# if len(password) < 8:
#     print("Password is too short.")
# elif not any(c.isupper() for c in password):
#     print("Password must contain at least one uppercase letter.")
# elif not any(c.islower() for c in password):
#     print("Password must contain at least one lowercase letter.")
# elif not any(c.isdigit() for c in password):
#     print("Password must contain at least one digit.")
# else:
#     print("Password is strong.")

     #or

 # Mini Project 2: Password Strength Checker

print("===================================")
print("      PASSWORD STRENGTH CHECKER")
print("===================================")

# input from user

password = input("\nEnter your password: ")

uppercase = False
lowercase = False
digit = False
special = False

# Check each character in password
for char in password:

    if char.isupper():
        uppercase = True

    elif char.islower():
        lowercase = True

    elif char.isdigit():
        digit = True

    elif not char.isalnum():
        special = True

# Check password length
length = len(password)

# Calculate password strength
score = 0

if length >= 8:
    score += 1

if uppercase:
    score += 1

if lowercase:
    score += 1

if digit:
    score += 1

if special:
    score += 1

# Display password conditions
print("\n========== PASSWORD ANALYSIS ==========")

print("Password Length:", length)
print("Contains Uppercase:", uppercase)
print("Contains Lowercase:", lowercase)
print("Contains Digit:", digit)
print("Contains Special Character:", special)

# Display strength
if score <= 2:
    print("\nPassword Strength: WEAK")

elif score <= 4:
    print("\nPassword Strength: MEDIUM")

else:
    print("\nPassword Strength: STRONG")

print("\n===================================")
print("       CHECKING COMPLETED")
print("===================================")
