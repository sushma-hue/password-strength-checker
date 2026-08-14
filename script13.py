#password

password = input("Enter your password: ")
uppercase = 0
lowercase = 0
digits = 0
special = 0

for ch in password:
    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
         digits += 1
    else:
        special += 1
print("uppercase = ",uppercase)
print("lowercase =",lowercase)
print("digits =",digits)
print("special =",special)
for ch in password:
    ch = uppercase + lowercase + digits + special
    print("length of password",ch)
    break
if len(password) < 6:
    strength = "weak"
    print("strength of password",strength)
elif uppercase > 0 and lowercase > 0 and digits > 0 and special > 0 :
    strength = "strong"
    print("strength of password",strength )

elif  uppercase > 0 and lowercase > 0:
    strength = "medium"
    print("strength of password",strength )



















