import random
from datetime import datetime
import os


ADMIN_USER = "admin"
ADMIN_PASS = "admin123"


def load_admins():
    admins = {}
    if os.path.exists("admins.txt"):
        with open("admins.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",", 1)
                if len(parts) == 2:
                    admins[parts[0]] = parts[1]
    else:
       
        with open("admins.txt", "w") as f:
            f.write(f"{ADMIN_USER},{ADMIN_PASS}")
        admins[ADMIN_USER] = ADMIN_PASS
    return admins

def save_admin(username, password):
 
    with open("admins.txt", "a") as f:
        f.write(f"{username},{password}")

class User:
    def __init__(self, E_roll="", name="", email="", branch="", year="", contact="", password=""):
        self.E_roll = E_roll
        self.name = name
        self.email = email
        self.branch = branch
        self.year = year
        self.contact = contact
        self.password = password

    def save(self):
        with open("users.txt", "a") as f:
            f.write(f"{self.E_roll},{self.name},{self.email},{self.branch},{self.year},{self.contact},{self.password}\n")

    @staticmethod
    def load_users():
        users = {}
        if os.path.exists("users.txt"):
            with open("users.txt", "r") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    e, n, em, b, y, c, p = line.split(",")
                    users[e] = User(e, n, em, b, y, c, p)
        return users
    
    @staticmethod
    def update_user(updated_user):
        users = User.load_users()
        users[updated_user.E_roll] = updated_user
        with open("users.txt", "w") as f:
            for u in users.values():
                f.write(f"{u.E_roll},{u.name},{u.email},{u.branch},{u.year},{u.contact},{u.password}\n")


class Quiz:
    questions = {
        "DSA": [
            ("What is the index of the first element in a standard array?", ["1","0","-1","n"], "0"),
            ("Which data structure follows the LIFO (Last In, First Out) principl?", ["Queue", "Stack", "Heap", "List"], "Stack"),
            ("What is the time complexity of accessing an element in an array by its index?", ["O(n)", "O(log n)", "O(n2)", "O(1)"], "O(1)"),
            ("A queue follows which principle?", ["LIFO (Last In First Out)", "FIFO (First In First Out)", "FILO (First In Last Out", "LILO (Last In Last Out)"], "FIFO (First In First Out)"),
            ("Which is non-linear DS?", ["Array", "Queue", "Tree", "Stack"], "Tree"),
            ("Which search algorithm requires the data to be sorted beforehand?",["Linear Search", "Binary Search", "Jump Search", "Exponential Search"],"Binary Search"),
            ("Which sorting algorithm is the fastest on average?", ["Bubble Sort", "Insertion Sort", "Merge Sort", "Selection Sort"], "Merge Sort"),
            ("What data structure is used in a breadth-first search (BFS) algorithm?", ["Stack", "Queue", "Linked List", "Tree"], "Queue"),
            ("Which of the following is not a characteristic of a linked list?", ["Dynamic Size", "Efficient Insertions/Deletions", "Contiguous Memory Allocation", "Uses Pointers"], "Contiguous Memory Allocation"),
            ("What is the worst-case time complexity of quicksort?", ["O(n log n)", "O(n2)", "O(n)", "O(log n)"], "O(n2)")
        ],
        "DBMS": [
            ("What is SQL?", ["Programming language", "Query language", "OS", "Compiler"], "Query language"),
            ("DBMS stands for?", ["Data Base Model System", "Database Management System", "Data Manage System", "None"], "Database Management System"),
            ("Primary key is?", ["Unique & Not NULL", "NULL allowed", "Duplicate allowed", "None"], "Unique & Not NULL"),
            ("Which joins tables?", ["JOIN", "SELECT", "DELETE", "UPDATE"], "JOIN"),
            ("Normalization reduces?", ["Redundancy", "Speed", "Size", "Security"], "Redundancy"),
            ("What does ACID stand for in DBMS?", ["Atomicity, Consistency, Isolation, Durability", "Accuracy, Consistency, Integrity, Durability", "Atomicity, Clarity, Isolation, Durability", "None of the above"], "Atomicity, Consistency, Isolation, Durability"),
            ("Which SQL command is used to remove a table and all its data?", ["DROP", "DELETE", "REMOVE", "TRUNCATE"], "DROP"),
            ("What is a foreign key in a database?", ["A key that uniquely identifies a record in its own table", "A key used to encrypt data", "A field in one table that refers to the primary key in another table", "None of the above"], "A field in one table that refers to the primary key in another table"),
            ("Which of the following is a NoSQL database?", ["MySQL", "PostgreSQL", "MongoDB", "SQLite"], "MongoDB"),
            ("What is denormalization in DBMS?", ["Process of organizing data to reduce redundancy", "Process of adding redundant data for performance improvement", "Process of deleting unnecessary data", "None of the above"], "Process of adding redundant data for performance improvement")
        ],
        "PYTHON": [
            ("Python is?", ["Low level", "High level", "Machine language", "None"], "High level"),
            ("Which keyword defines a function?", ["func", "define", "def", "fun"], "def"),
            ("List is?", ["Mutable", "Immutable", "Constant", "None"], "Mutable"),
            ("Which operator for power?", ["^", "**", "%", "//"], "**"),
            ("Dictionaries store?", ["Ordered pairs", "Key-value pairs", "Characters", "Loops"], "Key-value pairs"),
            ("What is the output of print(2**3)?", ["6", "8", "9", "5"], "8"),
            ("Which of the following is used to define a block of code in Python?", ["Curly braces {}", "Parentheses ()", "Indentation", "Square brackets []"], "Indentation"),
            ("What is the correct file extension for Python files?", [".pyth", ".pt", ".pyt", ".py"], ".py"),
            ("Which of the following is a mutable data type in Python?", ["Tuple", "String", "List", "Integer"], "List"),
            ("How do you start a comment in Python?", ["//", "#", "/*", "<!--"], "#")
        ]
    }

    @staticmethod
    def start_quiz(user):
        print("Choose Category:")
        print("1. DSA\n2. DBMS\n3. PYTHON")
        choice = input("Enter choice: ")

        category = { "1":"DSA", "2":"DBMS", "3":"PYTHON" }.get(choice)
        if not category:
            print("Invalid category")
            return
        
        qs = Quiz.questions[category]
        random.shuffle(qs)
        score = 0

        for q, opts, ans in qs[:10]:
            print(f"\n{q}")
            for idx, op in enumerate(opts, 1):
                print(f"{idx}. {op}")
            user_ans = input("Your answer: ")

            if user_ans.isdigit() and opts[int(user_ans)-1] == ans:
                score += 1

        total = 10
        print(f"\nScore: {score}/{total}")

        with open("scores.txt","a") as f:
            f.write(f"{user.E_roll},{category},{score}/{total},{datetime.now()}\n")


class System:
    def __init__(self):
        self.logged_user = None

    def register(self):
        print("Registration")
        e = input("Enrollment: ")
        users = User.load_users()
        if e in users:
            print("User already exists!")
            return

        n = input("Name: ")
        em = input("Email: ")
        b = input("Branch: ")
        y = input("Year: ")
        c = input("Contact: ")
        p = input("Password: ")

        user = User(e,n,em,b,y,c,p)
        user.save()
        print("Registration successful!")

    def login(self):
        print("Login")
        e = input("Enrollment: ")
        p = input("Password: ")

        users = User.load_users()
        if e in users and users[e].password == p:
            self.logged_user = users[e]
            print("Login successful!")
        else:
            print("Invalid credentials")

    def update_profile(self):
        if not self.logged_user:
            print("Login first")
            return
        print("Update details (leave blank to skip)")
        self.logged_user.name = input(f"Name ({self.logged_user.name}): ") or self.logged_user.name
        self.logged_user.email = input(f"Email ({self.logged_user.email}): ") or self.logged_user.email
        self.logged_user.branch = input(f"Branch ({self.logged_user.branch}): ") or self.logged_user.branch
        self.logged_user.year = input(f"Year ({self.logged_user.year}): ") or self.logged_user.year
        self.logged_user.contact = input(f"Contact ({self.logged_user.contact}): ") or self.logged_user.contact
        self.logged_user.password = input(f"Password({self.logged_user.password}): ") or self.logged_user.password

        User.update_user(self.logged_user)
        print("Profile Updated!")

    def show_profile(self): 
        if not self.logged_user:
            print("Login first")
            return
        u = self.logged_user
        print("Profile")
        print(f"Enrollment: {u.E_roll}\nName: {u.name}\nEmail: {u.email}\nBranch: {u.branch}\nYear: {u.year}\nContact: {u.contact}")

    def logout(self):
        if not self.logged_user:
            print("Login first")
            return
        else:
            self.logged_user = None
            print("Logged Out")

    def admin_login(self):
        print("Admin Login")
        uname = input("Username: ")
        pwd  = input("Password: ")
        admins = load_admins()
        if uname in admins and admins[uname] == pwd:
            print("Admin login successful.")
            while True:
                print("\n--- ADMIN MENU ---")
                print("1. View All Registered Users")
                print("2. View All Scores")
                print("3. Add New Admin")
                print("4. Back to Main Menu")
                choice = input("Enter choice: ").strip()
                if choice == "1":
                    self.view_all_users()
                elif choice == "2":
                    self.view_all_scores()
                elif choice == "3":
                    self.add_new_admin()
                elif choice == "4":
                    break
                else:
                    print("Invalid choice")
        else:
            print("Invalid admin credentials")

    def add_new_admin(self):
        print("Add New Admin")
        username = input("New admin username: ").strip()
        
        password = input("New admin password: ").strip()
        
        admins = load_admins()
        if username in admins:
            print("Admin username already exists.")
            return
        save_admin(username, password)
        print(f"Admin '{username}' added successfully.")

    def view_all_users(self):
        users = User.load_users()
        if not users:
            print("No registered users.")
            return
        print("Registered Users")
        for e_roll, u in users.items():
            print(f"Enrollment: {u.E_roll} | Name: {u.name} | Email: {u.email} | Branch: {u.branch} | Year: {u.year} | Contact: {u.contact}")

    def view_all_scores(self):
        if not os.path.exists("scores.txt"):
            print("scores.txt not found.")
            return

        with open("scores.txt", "r") as f:
            lines = [ln.strip() for ln in f if ln.strip()]

        if not lines:
            print("No scores available.")
            return

        print("Scores")
        for ln in lines:
            parts = ln.split(",")
            if len(parts) >= 4:
                e_roll = parts[0]
                category = parts[1]
                score = parts[2]
                timestamp = ",".join(parts[3:])
                print(f"Enrollment: {e_roll} | Category: {category} | Score: {score} | Time: {timestamp}")
            else:
                print(ln)

    def run(self):
        while True:
            print("STUDENT SYSTEM ")
            print("1 Register")
            print("2 Login")
            print("3 Profile")
            print("4 Update Profile")
            print("5 Quiz")
            print("6 Logout")
            print("7 Exit")
            print("8 Admin Login")
            
            ch = input("Enter choice: ")

            if ch=="1": self.register()
            elif ch=="2": self.login()
            elif ch=="3": self.show_profile()
            elif ch=="4": self.update_profile()
            elif ch=="5":
                if self.logged_user:
                    Quiz.start_quiz(self.logged_user)
                else:
                    print("Login first")
            elif ch=="6": self.logout()
            elif ch=="7": break
            elif ch=="8": self.admin_login()
            else: print("Invalid choice")


System().run()
