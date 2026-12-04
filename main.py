import string
import secrets

print("================================")
print("     PASSWORD STRENGTH ANALYZER")
print("================================")

password = input("Enter your password: ")

score = 0

# Check password length
if len(password) >= 12:
    score += 1
else:
    print("Suggestion: Use at least 12 characters.")

# Check uppercase letters
if any(ch.isupper() for ch in password):
    score += 1
else:
    print("Suggestion: Add uppercase letters.")

# Check lowercase letters
if any(ch.islower() for ch in password):
    score += 1
else:
    print("Suggestion: Add lowercase letters.")

# Check numbers
if any(ch.isdigit() for ch in password):
    score += 1
else:
    print("Suggestion: Add numbers.")

# Check special characters
if any(ch in string.punctuation for ch in password):
    score += 1
else:
    print("Suggestion: Add special characters.")

# Check common passwords
common = ["password", "123456", "qwerty", "admin"]

if password.lower() not in common:
    score += 1
else:
    print("Suggestion: Avoid common passwords.")

# Check repeated characters
if not any(password[i] == password[i+1] == password[i+2]
           for i in range(len(password)-2)):
    score += 1
else:
    print("Suggestion: Avoid repeated characters.")

# Display password strength
print("\n========== RESULT ==========")

print("Security Score:", score, "/ 7")

if score == 7:
    print("Password Strength: STRONG")
elif score >= 5:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: WEAK")

# Generate a stronger password
characters = string.ascii_letters + string.digits + string.punctuation

suggestion = ''.join(secrets.choice(characters) for i in range(16))

print("\nSuggested Strong Password:", suggestion)

print("============================")
