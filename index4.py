from cryptography.fernet import Fernet

# Generate key (Run once and save)
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as file:
        file.write(key)

# Load saved key
def load_key():
    with open("secret.key", "rb") as file:
        return file.read()

# Protect file (Encrypt)
def protect_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted = f.encrypt(data)

    with open(filename, "wb") as file:
        file.write(encrypted)

    print("File protected successfully")

# Restore file (Decrypt)
def restore_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    decrypted = f.decrypt(data)

    with open(filename, "wb") as file:
        file.write(decrypted)

    print("File restored successfully")


# Main program
print("1. Protect File")
print("2. Restore File")

choice = input("Enter choice: ")

# Create key if not available
try:
    load_key()
except:
    generate_key()

filename = input("Enter file name: ")

if choice == "1":
    protect_file(filename)

elif choice == "2":
    restore_file(filename)

else:
    print("Invalid choice")