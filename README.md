# 🔐 Secure Password Generator & Strength Analyzer

A Python-based cybersecurity project that generates cryptographically secure passwords and analyzes password strength using multiple security checks.

## 🚀 Features

### 🔑 Secure Password Generation

- Uses Python's `secrets` module for cryptographically secure random generation
- Supports passwords from 12 to 128 characters
- Automatically includes:
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Supports generating multiple passwords
- Each password can have a different length
- Uses an explicit allowed special-character set

### 🔎 Password Strength Analysis

The analyzer checks:

- Password length
- Uppercase characters
- Lowercase characters
- Numbers
- Special characters
- Estimated entropy
- Repeated character patterns
- Sequential patterns
- Common passwords

### 📊 Strength Rating

Passwords receive a final score and are classified as:

| Score | Rating |
|------:|--------|
| 0–2 | Weak |
| 3 | Fair |
| 4 | Strong |
| 5 | Very Strong |

## 🛡️ Security Concepts

This project demonstrates several basic cybersecurity concepts:

- Cryptographically secure random number generation
- Password policies
- Character-set analysis
- Password entropy
- Predictable password patterns
- Common-password detection
- Secure terminal password input

The project uses Python's `secrets` module instead of the standard `random` module because `secrets` is designed for security-sensitive random values.

Passwords entered for analysis are collected using Python's `getpass` module so they are not displayed in the terminal.

## 🛠️ Technologies

- Python 3
- `secrets`
- `string`
- `math`
- `getpass`

No external packages are required.

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/Naitik-coding/Python-project-Password-Generator.git
