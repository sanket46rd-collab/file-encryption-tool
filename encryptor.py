from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


def generate_key():
    # Ek nayi strong encryption key banata hai aur secret.key mein save karta hai
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    print(f"New encryption key generated and saved to '{KEY_FILE}'.")


def load_key():
    # Agar secret.key pehle se hai toh wahi load karta hai, warna nayi banata hai
    if not os.path.exists(KEY_FILE):
        generate_key()
    with open(KEY_FILE, "rb") as f:
        return f.read()


def encrypt_file(filename):
    # Key load karke file ke asli data ko encrypted format mein badalta hai
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as f:
        original_data = f.read()

    encrypted_data = fernet.encrypt(original_data)

    with open(filename, "wb") as f:
        f.write(encrypted_data)

    print(f"File '{filename}' encrypted successfully!")


def decrypt_file(filename):
    # secret.key ka use karke encrypted file ko wapas padhne layak banata hai
    if not os.path.exists(KEY_FILE):
        print("Error: 'secret.key' nahi mili! Pehle file encrypt karo.")
        return

    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as f:
        encrypted_data = f.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    with open(filename, "wb") as f:
        f.write(decrypted_data)

    print(f"File '{filename}' decrypted successfully!")


def main():
    print("=== File Encryption & Decryption Tool ===")
    print("1. Encrypt a file")
    print("2. Decrypt a file")
    choice = input("Choose an option (1 or 2): ").strip()

    filename = input("Enter file name (e.g., sample.txt): ").strip()
    if not os.path.exists(filename):
        print(f"Error: '{filename}' nahi mili! File ka naam check karo.")
        return

    if choice == "1":
        encrypt_file(filename)
    elif choice == "2":
        decrypt_file(filename)
    else:
        print("Invalid option! Sirf 1 ya 2 enter karo.")


if __name__ == "__main__":
    main()