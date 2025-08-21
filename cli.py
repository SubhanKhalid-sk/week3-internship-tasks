import subprocess

def run_command(command):
    subprocess.run(command, shell=True, check=True)

def init_repo():
    run_command("git init")
    run_command("git remote add origin https://github.com/SubhanKhalid-sk/Week2-internship-tasks.git")
    run_command('git config --global user.name "Your Name"')
    run_command('git config --global user.email "you@example.com"')

def add_note():
    note = input("Enter your note: ")
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    run_command("git pull origin main --allow-unrelated-histories")
    run_command("git add notes.txt")
    run_command('git commit -m "Add note"')
    run_command("git push origin main")

def list_notes():
    try:
        with open("notes.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No notes found.")

def search_note():
    keyword = input("Enter keyword to search: ")
    try:
        with open("notes.txt", "r") as f:
            for line in f:
                if keyword in line:
                    print(line.strip())
    except FileNotFoundError:
        print("No notes found.")

def delete_note():
    keyword = input("Enter keyword to delete: ")
    try:
        with open("notes.txt", "r") as f:
            lines = f.readlines()
        with open("notes.txt", "w") as f:
            for line in lines:
                if keyword not in line:
                    f.write(line)
        run_command("git pull origin main --allow-unrelated-histories")
        run_command("git add notes.txt")
        run_command(f'git commit -m "Delete note: {keyword}"')
        run_command("git push origin main")
    except FileNotFoundError:
        print("No notes found.")

def main():
    init_repo()
    while True:
        choice = input("Choose: add, list, search, delete, quit: ").lower()
        if choice == "add":
            add_note()
        elif choice == "list":
            list_notes()
        elif choice == "search":
            search_note()
        elif choice == "delete":
            delete_note()
        elif choice == "quit":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()