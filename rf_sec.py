import math
import string
import re
import random
import os
import time
from datetime import datetime

TOOL_NAME = "RF-SEC"
AUTHOR = "Ramez Fayez"

COMMON_PASSWORDS = [
    "123456", "password", "123456789",
    "qwerty", "abc123", "admin"
]

def banner():
    os.system("cls" if os.name == "nt" else "clear")
    print("\033[91m")
    print(r"""
██████╗ ███████╗      ███████╗███████╗ ██████╗
██╔══██╗██╔════╝      ██╔════╝██╔════╝██╔════╝
██████╔╝█████╗  █████╗███████╗█████╗  ██║     
██╔══██╗██╔══╝  ╚════╝╚════██║██╔══╝  ██║     
██║  ██║██║           ███████║███████╗╚██████╗
╚═╝  ╚═╝╚═╝           ╚══════╝╚══════╝ ╚═════╝

        RF-SEC v2.0
        Ramez Fayez Security Toolkit
""")
    print("\033[0m")


def format_time(seconds):
    if seconds < 60:
        return f"{seconds:.2f} sec"
    elif seconds < 3600:
        return f"{seconds/60:.2f} min"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"


def analyze(password):
    length = len(password)

    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digits = any(c in string.digits for c in password)
    has_symbols = any(c in string.punctuation for c in password)

    charset = 0
    if has_lower: charset += 26
    if has_upper: charset += 26
    if has_digits: charset += 10
    if has_symbols: charset += len(string.punctuation)

    if charset == 0:
        print("\033[91mInvalid password.\033[0m")
        return

    combinations = charset ** length
    entropy = length * math.log2(charset)

    online_speed = 1000
    offline_speed = 100_000_000_000

    print("\n\033[92m[+] Length:\033[0m", length)
    print("\033[92m[+] Charset Size:\033[0m", charset)
    print("\033[92m[+] Entropy:\033[0m", round(entropy, 2), "bits")
    print("\033[92m[+] Total Combinations:\033[0m", f"{combinations:,}")

    print("\n\033[93m[!] Online Attack (1K/s):\033[0m", format_time(combinations / online_speed))
    print("\033[93m[!] Offline Attack (100B/s):\033[0m", format_time(combinations / offline_speed))

    if password.lower() in COMMON_PASSWORDS:
        print("\033[91m[!] Common password detected!\033[0m")

    if re.search(r"(123|abc|qwerty)", password.lower()):
        print("\033[91m[!] Sequential pattern detected!\033[0m")

    if re.fullmatch(r"(.)\1+", password):
        print("\033[91m[!] Repeated characters detected!\033[0m")

    if entropy >= 128:
        print("\033[96m[✓] Military-Grade Strength\033[0m")
    elif entropy >= 80:
        print("\033[94m[✓] Strong Password\033[0m")
    else:
        print("\033[91m[!] Weak / Moderate Password\033[0m")


def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))


def main():
    while True:
        banner()
        print("1) Analyze Password")
        print("2) Generate Strong Password")
        print("3) Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            pwd = input("\nEnter password: ")
            analyze(pwd)
            input("\nPress Enter to continue...")

        elif choice == "2":
            length = int(input("Enter desired length: "))
            print("\nGenerated Password:\n", generate_password(length))
            input("\nPress Enter to continue...")

        elif choice == "3":
            print("\nExiting RF-SEC...")
            time.sleep(1.5)
            break

        else:
            print("\nInvalid option.")
            time.sleep(1)


if __name__ == "__main__":
    main()
