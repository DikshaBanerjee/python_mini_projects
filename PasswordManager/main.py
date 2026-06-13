import pyperclip;
import os;

file_name = "PasswordManager/passwords.txt";

def save_password():
    website = input("Enter the website: ")
    password = input("Enter the password: ")

    with open(file_name, "a") as file:
        file.write(f"{website} <~> {password}\n")

    print("Password saved successfully!")

def get_password():
    website = input("Enter website: ")
    with open(file_name, "r") as f:
        for line in f:
            if website in line:
                password = line.strip().split(" <~> ")[1] 
                pyperclip.copy(password) 
                print("Password copied to clipboard!") 
                break
        else:
            print("Website not found.")

def main():
    while True:
        print("Password Manager")
        print("1. Save Password")
        print("2. Get Password")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            save_password()
        elif choice == "2":
            get_password()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


main()
