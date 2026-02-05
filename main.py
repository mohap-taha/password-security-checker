# ==========================================
# Password Security Checker
# Author: Mohamed (Cyber Security Project)
# Language: Python
# Purpose: Check password strength (Security Awareness)
# ==========================================

import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("# Password is too short (minimum 8 characters)")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("# Add uppercase letters (A-Z)")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("# Add lowercase letters (a-z)")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("# Add numbers (0-9)")

    if re.search(r"[!@#$%^&*(),.?":{}|<>]", password):
        score += 1
    else:
        feedback.append("# Add special characters (!@#$...)")

    return score, feedback


def main():
    print("Password Security Checker")
    password = input("Enter password: ")
    score, feedback = check_password_strength(password)

    if score <= 2:
        print("WEAK")
    elif score <= 4:
        print("MEDIUM")
    else:
        print("STRONG")

    for f in feedback:
        print(f)


if __name__ == "__main__":
    main()
