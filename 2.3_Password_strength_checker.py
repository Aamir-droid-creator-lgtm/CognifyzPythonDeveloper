import re

def check_password_strength(password):
    strength_criteria = {
        "Length (8+ characters)": len(password) >= 8,
        "Contains uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase letter": bool(re.search(r"[a-z]", password)),
        "Contains digit": bool(re.search(r"[0-9]", password)),
        "Contains special character": bool(re.search(r"[\W_]", password)),
    }

    # Counting how many conditions are met
    score = sum(strength_criteria.values())

    print("\nPassword strength check:")
    for criterion, passed in strength_criteria.items():
        status = "✓" if passed else "✗"
        print(f" {status} {criterion}")

    # Evaluate password strength
    if score == 5:
        return "Strong password"
    elif 3 <= score < 5:
        return "Moderate password"
    else:
        return "Weak password"

# Taking input from user
user_password = input("Enter your password: ")
result = check_password_strength(user_password)
print("\nResult:", result)
