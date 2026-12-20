import getpass
import string

print("="*45)
print("  PASSWORD SECURITY ANALYSER")
print("="*45)

print("\nwelcome to Password Security  Analyser!")

#Get password securely
password = getpass.getpass("\nEnter password:")

#check password conditions
length= len(password)>=12
uppercase = any(char.isupper()for char in password)
lowercase = any(char.islower()for char in password)
digit = any(char.isdigit()for char in password)
special = any(char in string.punctuation for char in password)

#Common weak password
common_password=[
    "password"
    "1234567890"
    "qwert123"
    "admin123"
]

#Display analysis
print("==========PASSWORD ANALYSIS===========")

print("Length(12+):","YES"if length else "NO")
print("uppercase:","YES"if uppercase else "NO")
print("Lowercase:","YES"if digit else "NO")
print("Special Characters:","YES"if digit else "NO")


#Calculate score
score=sum([length,uppercase,lowercase,digit,special])

#Determine password strength
print("\n==========SECURITY RESULT============")


if password.lower()in common_password:
    print("strength:VERY WEAK")
    print("warning:This is common weak password!")


elif score==5:
    print("Strength:STRONG")


elif score>=3:
    print("Strength:MODERATE")


else:
    print("Strength:WEAK")


#Security suggestions
print("\n=========SUGGESTION==========")

if not length:
    print("-Use at least 12 characters.")


if not uppercase:
    print("-Add uppercase letter.")

if not lowercase:
    print("-Add lowercase letters.")

if not digit:
    print("-Add number.")

if not special:
    print("-Add special character.")


if score==5 and password.lower()not in common_password:
    print("Your password all basic checks!")


print("\nTHANK YOU FOR USING PASSWORD SECURITY ANALYSER!")

print("="*45)
