# Practice input, type conversion, and conditions.

# Ask the user for their age.
# If under 18 → print “You are not an adult”.
# Else → print “You are an adult”.
# Ask for birth year and calculate age (use 2025).

age=int(input("enter your age:"))
birth_year=int(input("enter your birth year:"))
if(age<18):
    print("you are not adult!")
else:
    print("you are an adult!")
print(f"your current age is {2025-birth_year}")

