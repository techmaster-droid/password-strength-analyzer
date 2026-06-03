password = input("Enter password: ")

found_uppercase = False
found_lowercase = False
found_number = False
found_special_character = False

#checking the password characters
for char in password:
    if char.isupper():
        found_uppercase = True
    if char.islower():
        found_lowercase = True
    if char.isdigit():
        found_number = True
    if not char.isalnum():
        found_special_character = True

score = 0
#checking pass or fail
if len(password) >= 8:
    score += 1

if found_uppercase:
    score += 1

if found_lowercase:
    score += 1
    
if found_number:
    score += 1

if found_special_character:
    score += 1

strength = ""
if score == 5:
    strength = "Strong"
elif score >= 3:
    strength = "Medium"
else:
    strength = "Weak"

print(f"""Password Score: {score}/5
Password Strength: {strength}""")