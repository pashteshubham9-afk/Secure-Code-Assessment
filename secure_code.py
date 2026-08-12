import hashlib

# Username
USERNAME = "admin"

# Password Hash (admin123)
PASSWORD_HASH = hashlib.sha256("admin123".encode()).hexdigest()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


print("=" * 50)
print("        Secure Login System")
print("=" * 50)

username = input("Enter Username: ")
password = input("Enter Password: ")

if username == USERNAME and hash_password(password) == PASSWORD_HASH:
    print("\nLogin Successful")
    print("Access Granted")
else:
    print("\nInvalid Username or Password")
    print("Access Denied")