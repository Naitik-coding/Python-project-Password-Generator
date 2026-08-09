# import secrets as sec
# import string as st

# char = st.ascii_letters + st.digits + st.punctuation
# length = int(input("Enter Length of Password: "))
# password = ""
# for i in range(length):
#     password += sec.choice(char)

# print("Password Generated:",password)    

# above is basic structure of an password generator now we will include proper password policies that one must follow : 
# Minimum length       : 8
# Maximum length       : 128
# Uppercase            : Required
# Lowercase            : Required
# Number               : Required
# Special character    : Required
# Spaces               : Not allowed

import secrets as sec
import string as st
import math
import getpass

MIN_LENGTH = 12
MAX_LENGTH = 128

upcase = st.ascii_uppercase
lowcase = st.ascii_lowercase
dg = st.digits
spc = st.punctuation

all_char = upcase + lowcase + dg + spc

COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "qwerty123",
    "admin",
    "admin123",
    "letmein",
    "welcome",
}

    
def generate_password(length):
    password = [sec.choice(upcase), 
                sec.choice(lowcase), 
                sec.choice(dg), 
                sec.choice(spc)]
        
    for i in range(length-4):
        password.append(sec.choice(all_char))
    
    sec.SystemRandom().shuffle(password)
    return "".join(password)



def  check_password_strength(password):
    score = 0
    if (len(password) >= 12):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in st.punctuation for c in password):
        score += 1
    return score    
# 26 lowercase
# 26 uppercase
# 10 digits
# 32-ish symbols
# entropy = L × log₂(character_pool_size)


def calculate_entropy(password):
    char_pool = 0
    if any(c.isupper() for c in password):
        char_pool += 26
    if any(c.islower() for c in password):
        char_pool += 26
    if any(c.isdigit() for c in password):
        char_pool += 10
    if any(c in st.punctuation for c in password):
        char_pool += len(st.punctuation)
    entropy = len(password)*math.log2(char_pool)
    return entropy


def has_repeated_characters(password):
    for i in range(len(password) - 2):
        if password[i] == password[i + 1] == password[i + 2]:
            return True

    return False

def has_sequential_pattern(password):
    password = password.lower()

    for i in range(len(password)-2):
        a = ord(password[i])
        b = ord(password[i+1])
        c = ord(password[i+2])

        if (b == a+1 and c == b+1):
            return True
        if(b == a-1 and c == b-1):
            return True
    return False  
  

def is_common_password(password):
    return password.lower() in  COMMON_PASSWORDS   



def get_strength_rating(password):
    score = check_password_strength(password)
    if(is_common_password(password)):
        score -= 3
    if(has_repeated_characters(password)):
        score -=1 
    if(has_sequential_pattern(password)):
        score -=2
    return max(score, 0)

def get_rating(score):
    if score <= 2:
        return "WEAK"
    elif score == 3:
        return "FAIR"
    elif score == 4:
        return "STRONG"
    else:
        return "VERY STRONG"

def analyze_password(password):
    score = check_password_strength(password)
    entropy = calculate_entropy(password)
    print("\n===== PASSWORD ANALYSIS =====")
    print(f"Length: {len(password)}")
    print(f"Basic Score: {score}/5")
    print(f"Estimated Entropy: {entropy:.2f} bits")
    if has_repeated_characters(password):
        print("Repeated characters: WARNING")
    else:
        print("Repeated characters: OK")
    
    if has_sequential_pattern(password):
        print("Sequential pattern: WARNING")
    else:
        print("Sequential pattern: OK")
    
    if is_common_password(password):
        print("Common password: WARNING")
    else:
        print("Common password: OK")
    final_score = get_strength_rating(password)
    rating = get_rating(final_score)
    print(f"Strength: {rating}")
    print(f"Final Score: {final_score}/5") 

def get_password_length():

    while True:

        try:
            length = int(input("Enter Password Length: "))

            if length < MIN_LENGTH:
                print(
                    f"Password must be at least "
                    f"{MIN_LENGTH} characters long."
                )
                continue

            if length > MAX_LENGTH:
                print(
                    f"Password cannot be longer than "
                    f"{MAX_LENGTH} characters."
                )
                continue

            return length

        except ValueError:
            print("Please enter a valid number.")

def get_password_count():

    while True:

        try:
            count = int(input("How many passwords do you want? "))

            if count < 1:
                print("You must generate at least 1 password.")
                continue

            if count > 20:
                print("You can generate a maximum of 20 passwords at a time.")
                continue

            return count

        except ValueError:
            print("Please enter a valid number.")     

def main():
    while True:

        print("\n===== SECURE PASSWORD TOOL =====")
        print("1. Generate Password")
        print("2. Check Password Strength")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            count = get_password_count()
            print("\n===== GENERATING PASSWORDS =====")
            for i in range(count):
                print(f"\nPassword {i + 1}")
                length = get_password_length()
                password = generate_password(length)
                print(f"Generated Password: {password}")
            break

        elif choice == "2":
            password = getpass.getpass("Enter your current Password: ")
            analyze_password(password)
            break

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2 or 3.")

if __name__ == "__main__":
    main()

