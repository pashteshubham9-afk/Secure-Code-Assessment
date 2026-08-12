# 🔐 Secure Code Assessment

A Python-based **Secure Code Assessment** project developed as part of the **CodSoft Cyber Security Internship**.

This project demonstrates how to examine source code, identify common security weaknesses, perform a manual security review, and improve the security of a simple Python login application.

The assessment focuses on identifying a **Hardcoded Password vulnerability** and improving the implementation using **password hashing**.

---

# 📖 About The Project

The **Secure Code Assessment** project demonstrates a basic security review of a Python login application.

Two versions of the application are included:

- `vulnerable_code.py` – Contains an insecure hardcoded password.
- `secure_code.py` – Implements an improved password verification approach using SHA-256 hashing.

The project demonstrates practical cybersecurity concepts such as:

- Source Code Security Review
- Vulnerability Identification
- Hardcoded Credential Detection
- Secure Coding Practices
- Password Hashing
- Security Improvement
- Manual Security Assessment

This project was developed according to **Task 3 – Secure Code Assessment** of the CodSoft Cyber Security Internship.

---

# 🎯 Objective

The main objectives of this project are:

- Examine application source code for security weaknesses.
- Identify insecure coding practices.
- Perform a manual security assessment.
- Document identified vulnerabilities.
- Recommend secure coding practices.
- Implement an improved version of the application.
- Compare vulnerable and improved implementations.

---

# ✨ Features

- Simple Python login application
- Vulnerable login implementation
- Secure/improved login implementation
- Hardcoded password vulnerability demonstration
- Password hashing using SHA-256
- Manual source code security review
- Before-and-after security comparison
- Command-line interface
- Beginner-friendly cybersecurity project

---

# 🛠 Technologies Used

- Python 3
- Python `hashlib`
- VS Code
- Command Prompt
- Windows

---

# 📂 Project Structure

```text
CODSOFT_TASK_3/
│
├── vulnerable_code.py
├── secure_code.py
├── README.md
│
└── screenshots/
    ├── vulnerable_login.png
    └── secure_login.png
```

---

# 🔍 Security Assessment

## Vulnerability Identified

### 1. Hardcoded Password

The vulnerable application directly stores the username and password inside the source code.

Example:

```python
if username == "admin" and password == "admin123":
    print("Login Successful")
```

The password is therefore visible directly in the source code.

### Risk

If unauthorized users gain access to the source code, the hardcoded password can be exposed.

Hardcoded credentials are considered an insecure coding practice because credentials should not be stored directly in application source code.

---

# ⚠️ Vulnerable Application

The file:

```text
vulnerable_code.py
```

contains the insecure login implementation.

The application accepts the username and password and compares them directly with hardcoded credentials.

### Vulnerable Code

```python
username = input("Enter Username: ")
password = input("Enter Password: ")

if username == "admin" and password == "admin123":
    print("Login Successful")
else:
    print("Invalid Username or Password")
```

---

# 🛡️ Recommended Security Practice

To improve the security of the application:

- Avoid storing passwords directly in source code.
- Do not expose plaintext credentials.
- Use password hashing for password verification.
- Protect credentials from unnecessary source-code exposure.
- Follow secure coding practices when handling authentication data.

For a production application, a dedicated password-hashing algorithm such as **bcrypt, scrypt, or Argon2** should be preferred.

---

# 🔐 Secure Implementation

The improved version is available in:

```text
secure_code.py
```

The application uses Python's `hashlib` library to create a SHA-256 hash of the password before comparison.

Example:

```python
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
```

The login process then compares the generated hash with the stored password hash.

```python
if username == USERNAME and hash_password(password) == PASSWORD_HASH:
    print("\nLogin Successful")
    print("Access Granted")
```

---

# 🔄 Before vs After

| Security Aspect | Vulnerable Version | Improved Version |
|---|---|---|
| Password Storage | Plain text in source code | Password hash |
| Password Comparison | Direct comparison | Hash comparison |
| Credential Exposure | Higher | Reduced |
| Security Practice | Insecure | Improved |
| Source Code Review | Vulnerability found | Vulnerability addressed |

---

# ▶️ How To Run

## Step 1: Install Python

Check Python installation:

```bash
python --version
```

If Python is installed, the version will be displayed.

---

## Step 2: Open Project Folder

Open Command Prompt and move to the project directory:

```bash
cd /d C:\Users\admin\Downloads\GitHub\CODSOFT_TASK_3
```

---

## Step 3: Run Vulnerable Version

Run:

```bash
python vulnerable_code.py
```

Enter the demonstration credentials when prompted.

Example:

```text
Enter Username: admin
Enter Password: admin123
Login Successful
```

---

## Step 4: Run Improved Version

Run:

```bash
python secure_code.py
```

Example:

```text
==================================================
        Secure Login System
==================================================
Enter Username: admin
Enter Password: admin123

Login Successful
Access Granted
```

---

# 📷 Screenshots

## Vulnerable Login

The vulnerable application successfully runs with the demonstration credentials.

![Vulnerable Login](screenshots/vulnerable_login.png)

---

## Secure Login

The improved application performs password verification using the hashed password.

![Secure Login](screenshots/secure_login.png)

---

# 📚 Security Concepts Used

- Secure Code Review
- Source Code Analysis
- Vulnerability Identification
- Hardcoded Credentials
- Password Security
- Password Hashing
- Authentication Security
- Secure Coding Practices
- Manual Security Assessment
- Risk Identification

---

# 🧪 Assessment Method

The security assessment was performed manually using the following process:

1. Reviewed the Python source code.
2. Examined the authentication logic.
3. Identified the hardcoded password.
4. Analyzed the security risk.
5. Recommended password protection improvements.
6. Implemented an improved login system.
7. Tested the vulnerable version.
8. Tested the improved version.
9. Compared the two implementations.
10. Documented the findings and recommended fix.

---

# 📊 Security Assessment Result

| Finding | Severity | Status |
|---|---|---|
| Hardcoded Password | Medium | ✅ Addressed |
| Plaintext Credential Comparison | Medium | ✅ Improved |
| Password Hash Verification | Improvement | ✅ Implemented |

> **Note:** This is an educational cybersecurity project. The improved SHA-256 implementation demonstrates the concept of hashing, while production authentication systems should use dedicated password-hashing algorithms such as Argon2 or bcrypt.

---

# 🎓 CodSoft Task 3 Requirements

This project addresses the major requirements of **Task 3 – Secure Code Assessment**:

- ✅ Application developed using Python
- ✅ Source code examined
- ✅ Security weakness identified
- ✅ Manual security review performed
- ✅ Secure coding practice recommended
- ✅ Improved implementation created
- ✅ Vulnerability and recommended fix documented

---

# 🎯 Future Improvements

- Use Argon2 or bcrypt for password hashing.
- Store credentials using secure configuration or environment variables.
- Add account lockout after repeated failed attempts.
- Add password strength validation.
- Add multi-factor authentication.
- Add security logging.
- Perform automated static code analysis.
- Add unit and security tests.

---

# ⚠ Disclaimer

This project is developed **only for educational and ethical cybersecurity purposes**.

The vulnerable code is intentionally insecure and is included only to demonstrate security assessment concepts.

Do not use the vulnerable implementation in a real production application.

---

# 🤝 Contributing

Contributions are welcome.

Steps:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Push the branch.
6. Create a Pull Request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

## Shubham Sudhakar Pashte

Diploma in Computer Science & Engineering Student

Cybersecurity Enthusiast | Data Science with Python Learner

---

## GitHub

https://github.com/pashteshubham9-afk

## Repository

[https://github.com/pashteshubham9-afk/Secure-Code-Assessment](https://github.com/pashteshubham9-afk/Secure-Code-Assessment)

## LinkedIn

www.linkedin.com/in/shubham-pashte-36b6153b2

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support motivates me to continue learning and building cybersecurity projects.
