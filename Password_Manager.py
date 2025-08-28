import random
import string

def generate_password(length=12):
    characters=string.ascii_letters + string.digits + string.punctuation
    password=""

    for i in range(length):
        password += random.choice(characters)

    return password


def save_password(website, username, password):
    with open("passwords.txt", "a") as file:
        file.write(f"{website} | {username} | {password}\n")

def view_passwords():
    try:
        with open("passwords.txt", "r") as file:
            print("\nSaved Passwords:")
            for line in file:
                print(line)
    except FileNotFoundError:
        print("No passwords saved yet.")

def main():
    while True:
        print("\n---Password Manager---")
        print("1. Generate and Save Password")
        print("2. View Saved Passwords")
        print("3. Exit")
        choice=input("Choose an option (1-3): ")

        if choice=="1":
            website=input("Enter website name: ")
            username=input("Enter username/email: ")
            password=generate_password()
            save_password(website, username, password)
            print(f"Generated Password: {password} (saved!)")
        elif choice=="2":
            view_passwords()
        elif choice=="3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
