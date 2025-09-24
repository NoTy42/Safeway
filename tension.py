import os
import sys
import time
import random
from concurrent.futures import ThreadPoolExecutor

# Clear screen function
def clear():
    os.system('clear')

# Banner
def banner():
    print(f"""
\033[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
\033[1;32m      WELCOME TO SANA'S FB TOOL
\033[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
\033[1;33mAuthor : SNN4
\033[1;33mVersion: 1.0
\033[1;31m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

# Menu
def menu():
    print("""
\033[1;34m[1] Start FB Checker
[2] View OK Results
[3] View CP Results
[0] Exit
""")
    choice = input("\033[1;32mSelect Option ▶ \033[1;37m")
    if choice == "1":
        start_checker()
    elif choice == "2":
        view_results("OK.txt")
    elif choice == "3":
        view_results("CP.txt")
    elif choice == "0":
        exit()
    else:
        print("\033[1;31mInvalid Option!")
        time.sleep(1)
        clear()
        banner()
        menu()

# View results
def view_results(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            print(f.read())
    else:
        print(f"\033[1;31m{filename} not found!")
    input("\nPress Enter to return to menu...")
    clear()
    banner()
    menu()

# FB Checker Function
def start_checker():
    clear()
    banner()
    print("\033[1;34mEnter user IDs or emails (comma separated):")
    ids = input("\033[1;32mIDs ▶ \033[1;37m").split(",")
    print("\033[1;34mEnter passwords (comma separated):")
    passwords = input("\033[1;32mPasswords ▶ \033[1;37m").split(",")

    print("\033[1;33mStarting checker...\n")
    time.sleep(1)

    def login(user):
        uid, pw_list = user
        for pw in pw_list:
            time.sleep(random.uniform(0.5,1.5))
            # Simulated login success/fail
            if random.randint(1, 10) > 7:
                print(f"\033[1;32m[OK] {uid} | {pw}")
                with open("OK.txt", "a") as ok:
                    ok.write(f"{uid} | {pw}\n")
                break
            else:
                print(f"\033[1;31m[CP] {uid} | {pw}")
                with open("CP.txt", "a") as cp:
                    cp.write(f"{uid} | {pw}\n")
                break

    users = [(uid, passwords) for uid in ids]
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(login, users)

    print("\n\033[1;33mChecking completed!")
    input("Press Enter to return to menu...")
    clear()
    banner()
    menu()

# Main
if __name__ == "__main__":
    clear()
    banner()
    menu()