import re

def check_strength(password):
    score = 0

    # Conditions
    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Strength levels
    if score <= 2:
        return "Weak ❌"
    elif score == 3 or score == 4:
        return "Medium ⚠️"
    else:
        return "Strong ✅"


def suggestions(password):
    tips = []

    if len(password) < 8:
        tips.append("Use at least 8 characters")
    if not re.search(r"[A-Z]", password):
        tips.append("Add uppercase letters")
    if not re.search(r"[a-z]", password):
        tips.append("Add lowercase letters")
    if not re.search(r"[0-9]", password):
        tips.append("Include numbers")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        tips.append("Add special characters")

    return tips


def main():
    password = input("Enter your password: ")

    strength = check_strength(password)
    print("\nPassword Strength:", strength)

    tips = suggestions(password)

    if tips:
        print("\nSuggestions to improve:")
        for tip in tips:
            print("-", tip)
    else:
        print("\nGreat password! 🔥")


if __name__ == "__main__":
    main()