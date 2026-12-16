import secrets, string
length=int(input("Password length (minimum 4): "))
symbols=input("Include symbols? (y/n): ").lower()=="y"
if length<4: print("Length must be at least 4.")
else:
    chars=string.ascii_letters+string.digits+("!@#$%&*?" if symbols else "")
    required=[secrets.choice(string.ascii_lowercase),secrets.choice(string.ascii_uppercase),secrets.choice(string.digits)]
    if symbols: required.append(secrets.choice("!@#$%&*?"))
    result=required+[secrets.choice(chars) for _ in range(length-len(required))]
    secrets.SystemRandom().shuffle(result)
    print("Password:", "".join(result))
