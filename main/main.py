import json
import os
import secrets
import string

VAULT_FILE = "vault.json"

# ----------- Helpers -----------

def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {}
    with open(VAULT_FILE, "r") as f:
        return json.load(f)

def save_vault(vault):
    with open(VAULT_FILE, "w") as f:
        json.dump(vault, f, indent=4)

def generate_password(length=12):
    alphabet = string.ascii_letters + string.digits + "!@#$%&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

# ----------- Actions -----------

def add_password(vault):
    name = input("Website/App name: ")
    username = input("Username: ")

    use_generated = input("Generate password? (y/n): ").lower()

    if use_generated == "y":
        password = generate_password()
        print("Generated:", password)
    else:
        password = input("Password: ")

    vault[name] = {
        "username": username,
        "password": password
    }

    save_vault(vault)
    print("Saved!")

def view_password(vault):
    name = input("Entry name: ")
    if name in vault:
        print("\nUsername:", vault[name]["username"])
        print("Password:", vault[name]["password"])
    else:
        print("Not found.")

def list_entries(vault):
    if not vault:
        print("No entries yet.")
        return
    print("Entries:")
    for name in vault:
        print("-", name)

def delete_entry(vault):
    name = input("Entry to delete: ")
    if name in vault:
        del vault[name]
        save_vault(vault)
        print("Deleted.")
    else:
        print("Not found.")

# ----------- Main Loop -----------

def main():
    vault = load_vault()

    while True:
        print("\n--- Simple Password Manager ---")
        print("1. Add password")
        print("2. View password")
        print("3. List entries")
        print("4. Delete entry")
        print("5. Quit")

        choice = input("Choose: ")

        if choice == "1":
            add_password(vault)
        elif choice == "2":
            view_password(vault)
        elif choice == "3":
            list_entries(vault)
        elif choice == "4":
            delete_entry(vault)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
