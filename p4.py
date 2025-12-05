print("🔐 Password Validator")

while True:
    password = input("\nEnter a password (or type 'exit' to quit): ")

    if password.lower() == "exit":
        print("Goodbye!")
        break

    has_length = len(password) >= 6
    has_number = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)

    if has_length and has_number and has_upper:
        print("✅ Password Accepted")
    else:
        print("❌ Password Invalid (must have 6 chars, 1 number, 1 capital letter)")
