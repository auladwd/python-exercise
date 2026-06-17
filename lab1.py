# Lab 1: Smart Survey Onboarding Engine

name = input("Enter your name: ")
age = int(input("Enter your age: "))
developer = input("Are you a developer? (yes/no): ").lower()

if age < 18:
    tier = "Tier 3: Guest"
elif age >= 18 and developer == "yes":
    tier = "Tier 1: Admin Infrastructure Access"
else:
    tier = "Tier 2: Standard Executive Access"

print(f"""
Name: {name}
Age: {age}
Developer: {developer}
Access Level: {tier}
""")