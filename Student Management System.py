# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("800x600")
#         self.configure(bg="#f4f4f4")
#         self.current_user = None
#         self.init_db()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:")
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:")
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login)
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register)
#         register_button.grid(row=3, columnspan=2)
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:")
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:")
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):")
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register)
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login)
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students)
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records)
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin)
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification)
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement)
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login)
#         back_button.grid(row=4, columnspan=2, pady=20)
#
#     def manage_students(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.manage_students_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.manage_students_frame.pack(padx=10, pady=10, expand=True)
#
#         add_student_button = ttk.Button(self.manage_students_frame, text="Add Student", command=self.add_student)
#         add_student_button.grid(row=0, columnspan=2, pady=10)
#
#         delete_student_button = ttk.Button(self.manage_students_frame, text="Delete Student", command=self.delete_student)
#         delete_student_button.grid(row=1, columnspan=2, pady=10)
#
#         modify_student_button = ttk.Button(self.manage_students_frame, text="Modify Student", command=self.modify_student)
#         modify_student_button.grid(row=2, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.manage_students_frame, text="Back", command=self.show_dashboard)
#         back_button.grid(row=3, columnspan=2, pady=20)
#
#     def add_student(self):
#         student_id = simpledialog.askstring("Add Student", "Enter student ID:")
#         name = simpledialog.askstring("Add Student", "Enter student name:")
#         grade = simpledialog.askstring("Add Student", "Enter student grade:")
#         schedule = simpledialog.askstring("Add Student", "Enter student schedule:")
#
#         if student_id and name and grade and schedule:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO students (student_id, name, grade, schedule) VALUES (?, ?, ?, ?)",
#                            (student_id, name, grade, schedule))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student added successfully!")
#         else:
#             messagebox.showerror("Error", "All fields are required.")
#
#     def delete_student(self):
#         student_id = simpledialog.askstring("Delete Student", "Enter student ID to delete:")
#
#         if student_id:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student deleted successfully!")
#         else:
#             messagebox.showerror("Error", "Student ID is required.")
#
#     def modify_student(self):
#         student_id = simpledialog.askstring("Modify Student", "Enter student ID to modify:")
#
#         if student_id:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
#             student = cursor.fetchone()
#
#             if student:
#                 new_name = simpledialog.askstring("Modify Student", "Enter new name:", initialvalue=student[2])
#                 new_grade = simpledialog.askstring("Modify Student", "Enter new grade:", initialvalue=student[3])
#                 new_schedule = simpledialog.askstring("Modify Student", "Enter new schedule:", initialvalue=student[4])
#
#                 if new_name and new_grade and new_schedule:
#                     cursor.execute("UPDATE students SET name=?, grade=?, schedule=? WHERE student_id=?",
#                                    (new_name, new_grade, new_schedule, student_id))
#                     conn.commit()
#                     messagebox.showinfo("Success", "Student data modified successfully!")
#                 else:
#                     messagebox.showerror("Error", "All fields are required.")
#             else:
#                 messagebox.showerror("Error", "Student ID not found.")
#             conn.close()
#
#     def view_records(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.view_records_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.view_records_frame.pack(padx=10, pady=10, expand=True)
#
#         treeview = ttk.Treeview(self.view_records_frame, columns=("Student ID", "Name", "Grade", "Schedule"), show="headings")
#         treeview.heading("Student ID", text="Student ID")
#         treeview.heading("Name", text="Name")
#         treeview.heading("Grade", text="Grade")
#         treeview.heading("Schedule", text="Schedule")
#         treeview.pack(fill="both", expand=True)
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM students")
#         students = cursor.fetchall()
#
#         for student in students:
#             treeview.insert("", "end", values=(student[1], student[2], student[3], student[4]))
#
#         conn.close()
#
#         back_button = ttk.Button(self.view_records_frame, text="Back", command=self.show_dashboard)
#         back_button.pack(pady=10)
#
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()








#
# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("1000x700")
#         self.configure(bg="#e0f7fa")
#         self.current_user = None
#         self.init_db()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login, style="TButton")
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register, style="TButton")
#         register_button.grid(row=3, columnspan=2)
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):", background="#ffeb3b", font=("Arial", 12))
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register, style="TButton")
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students, style="TButton")
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records, style="TButton")
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin, style="TButton")
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification, style="TButton")
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement, style="TButton")
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=20)
#
#         # Floating Strings for Upcoming Events (Student and Admin view)
#         self.event_label = tk.Label(self.dashboard_frame, text="Upcoming Event: Sports Day on 25th December", font=("Arial", 14), fg="blue", bg="#e0f7fa")
#         self.event_label.grid(row=5, columnspan=2, pady=10)
#
#         # Support Section with "Register a Complaint" Button
#         support_label = ttk.Label(self.dashboard_frame, text="Facing issues? Contact our support team.", font=("Arial", 12), fg="red", bg="#e0f7fa")
#         support_label.grid(row=6, columnspan=2, pady=5)
#
#         register_complaint_button = ttk.Button(self.dashboard_frame, text="Register a Complaint", command=self.register_complaint, style="TButton")
#         register_complaint_button.grid(row=7, columnspan=2, pady=10)
#
#     def manage_students(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         manage_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         manage_frame.pack(padx=10, pady=10, expand=True)
#
#         add_button = ttk.Button(manage_frame, text="Add Student", command=self.add_student, style="TButton")
#         add_button.grid(row=0, columnspan=2, pady=10)
#
#         delete_button = ttk.Button(manage_frame, text="Delete Student", command=self.delete_student, style="TButton")
#         delete_button.grid(row=1, columnspan=2, pady=10)
#
#         modify_button = ttk.Button(manage_frame, text="Modify Student", command=self.modify_student, style="TButton")
#         modify_button.grid(row=2, columnspan=2, pady=10)
#
#         back_button = ttk.Button(manage_frame, text="Back", command=self.show_dashboard, style="TButton")
#         back_button.grid(row=3, columnspan=2, pady=10)
#
#     def add_student(self):
#         student_id = simpledialog.askstring("Add Student", "Enter student ID:")
#         name = simpledialog.askstring("Add Student", "Enter name:")
#         grade = simpledialog.askstring("Add Student", "Enter grade:")
#         schedule = simpledialog.askstring("Add Student", "Enter schedule:")
#
#         if student_id and name and grade and schedule:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO students (student_id, name, grade, schedule) VALUES (?, ?, ?, ?)",
#                            (student_id, name, grade, schedule))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student added successfully!")
#         else:
#             messagebox.showerror("Error", "All fields are required.")
#
#     def delete_student(self):
#         student_id = simpledialog.askstring("Delete Student", "Enter student ID to delete:")
#         if student_id:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student deleted successfully!")
#
#     def modify_student(self):
#         student_id = simpledialog.askstring("Modify Student", "Enter student ID to modify:")
#         if student_id:
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
#             student = cursor.fetchone()
#             if student:
#                 new_name = simpledialog.askstring("Modify Student", "Enter new name:", initialvalue=student[2])
#                 new_grade = simpledialog.askstring("Modify Student", "Enter new grade:", initialvalue=student[3])
#                 new_schedule = simpledialog.askstring("Modify Student", "Enter new schedule:", initialvalue=student[4])
#                 cursor.execute("UPDATE students SET name=?, grade=?, schedule=? WHERE student_id=?",
#                                (new_name, new_grade, new_schedule, student_id))
#                 conn.commit()
#                 messagebox.showinfo("Success", "Student data modified successfully!")
#             else:
#                 messagebox.showerror("Error", "Student ID not found.")
#             conn.close()
#
#     def view_records(self):
#         pass
#
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
#     def register_complaint(self):
#         complaint = simpledialog.askstring("Register Complaint", "Enter your complaint:")
#         if complaint:
#             messagebox.showinfo("Complaint Registered", "Your complaint has been registered.")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()







# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("1000x700")
#         self.configure(bg="#e0f7fa")
#         self.current_user = None
#         self.init_db()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login, style="TButton")
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register, style="TButton")
#         register_button.grid(row=3, columnspan=2)
#
#         self.style = ttk.Style(self)
#         self.style.configure("TButton", padding=6, relief="flat", background="#008CBA", foreground="white")
#         self.style.configure("TButton", font=("Arial", 12))
#         self.style.map("TButton", background=[('active', '#005F73')])
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):", background="#ffeb3b", font=("Arial", 12))
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register, style="TButton")
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students, style="TButton")
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records, style="TButton")
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin, style="TButton")
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification, style="TButton")
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement, style="TButton")
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=20)
#
#         # Floating Strings for Upcoming Events (Student and Admin view)
#         self.event_label = tk.Label(self.dashboard_frame, text="Upcoming Event: Sports Day on 25th December", font=("Arial", 14), fg="blue", bg="#e0f7fa")
#         self.event_label.grid(row=5, columnspan=2, pady=10)
#
#         # Support Section with "Register a Complaint" Button
#         support_label = ttk.Label(self.dashboard_frame, text="Facing issues? Contact our support team.", font=("Arial", 12), fg="red", bg="#e0f7fa")
#         support_label.grid(row=6, columnspan=2, pady=5)
#
#         register_complaint_button = ttk.Button(self.dashboard_frame, text="Register a Complaint", command=self.register_complaint, style="TButton")
#         register_complaint_button.grid(row=7, columnspan=2, pady=10)
#
#     def manage_students(self):
#         # Similar to adding, modifying, and deleting records functionality
#         pass
#
#     def view_records(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM students")
#         students = cursor.fetchall()
#         conn.close()
#
#         records_window = tk.Toplevel(self)
#         records_window.title("Student Records")
#
#         table = ttk.Treeview(records_window, columns=("ID", "Student ID", "Name", "Grade", "Schedule"), show="headings")
#         table.heading("ID", text="ID")
#         table.heading("Student ID", text="Student ID")
#         table.heading("Name", text="Name")
#         table.heading("Grade", text="Grade")
#         table.heading("Schedule", text="Schedule")
#         table.pack(fill="both", expand=True)
#
#         for student in students:
#             table.insert("", "end", values=student)
#
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
#     def register_complaint(self):
#         complaint = simpledialog.askstring("Register Complaint", "Enter your complaint:")
#         if complaint:
#             messagebox.showinfo("Complaint Registered", "Your complaint has been registered.")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()




# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("1000x700")
#         self.configure(bg="#e0f7fa")
#         self.current_user = None
#         self.init_db()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login, style="TButton")
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register, style="TButton")
#         register_button.grid(row=3, columnspan=2)
#
#         self.style = ttk.Style(self)
#         self.style.configure("TButton", padding=6, relief="flat", background="#008CBA", foreground="white")
#         self.style.configure("TButton", font=("Arial", 12))
#         self.style.map("TButton", background=[('active', '#008CBA')])
#
#         self.style.configure("TEntry", font=("Arial", 12))
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):", background="#ffeb3b", font=("Arial", 12))
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register, style="TButton")
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students, style="TButton")
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records, style="TButton")
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin, style="TButton")
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification, style="TButton")
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement, style="TButton")
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=20)
#
#         self.event_label = tk.Label(self.dashboard_frame, text="Upcoming Event: Sports Day on 25th December", font=("Arial", 14), fg="blue", bg="#e0f7fa")
#         self.event_label.grid(row=5, columnspan=2, pady=10)
#
#         support_label = ttk.Label(self.dashboard_frame, text="Facing issues? Contact our support team.", font=("Arial", 12), fg="red", bg="#e0f7fa")
#         support_label.grid(row=6, columnspan=2, pady=5)
#
#         complaint_button = ttk.Button(self.dashboard_frame, text="Register a Complaint", command=self.register_complaint, style="TButton")
#         complaint_button.grid(row=7, columnspan=2, pady=10)
#
#     def manage_students(self):
#         def add_student():
#             student_id = simpledialog.askstring("Add Student", "Enter student ID:")
#             name = simpledialog.askstring("Add Student", "Enter student name:")
#             grade = simpledialog.askstring("Add Student", "Enter student grade:")
#             schedule = simpledialog.askstring("Add Student", "Enter student schedule:")
#
#             if not student_id or not name or not grade or not schedule:
#                 messagebox.showerror("Error", "All fields are required.")
#                 return
#
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO students (student_id, name, grade, schedule) VALUES (?, ?, ?, ?)",
#                            (student_id, name, grade, schedule))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student added successfully.")
#
#         def delete_student():
#             student_id = simpledialog.askstring("Delete Student", "Enter student ID to delete:")
#
#             if not student_id:
#                 messagebox.showerror("Error", "Student ID is required.")
#                 return
#
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student deleted successfully.")
#
#         def modify_student():
#             student_id = simpledialog.askstring("Modify Student", "Enter student ID to modify:")
#
#             if not student_id:
#                 messagebox.showerror("Error", "Student ID is required.")
#                 return
#
#             conn = sqlite3.connect("student_management.db")
#             cursor = conn.cursor()
#             cursor.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
#             student = cursor.fetchone()
#
#             if not student:
#                 messagebox.showerror("Error", "Student not found.")
#                 conn.close()
#                 return
#
#             name = simpledialog.askstring("Modify Student", "Enter new name (leave blank to keep current):", initialvalue=student[2])
#             grade = simpledialog.askstring("Modify Student", "Enter new grade (leave blank to keep current):", initialvalue=student[3])
#             schedule = simpledialog.askstring("Modify Student", "Enter new schedule (leave blank to keep current):", initialvalue=student[4])
#
#             cursor.execute("UPDATE students SET name=?, grade=?, schedule=? WHERE student_id=?",
#                            (name if name else student[2], grade if grade else student[3], schedule if schedule else student[4], student_id))
#             conn.commit()
#             conn.close()
#             messagebox.showinfo("Success", "Student data modified successfully.")
#
#         add_button = ttk.Button(self.dashboard_frame, text="Add Student", command=add_student, style="TButton")
#         add_button.grid(row=8, columnspan=2, pady=10)
#
#         delete_button = ttk.Button(self.dashboard_frame, text="Delete Student", command=delete_student, style="TButton")
#         delete_button.grid(row=9, columnspan=2, pady=10)
#
#         modify_button = ttk.Button(self.dashboard_frame, text="Modify Student", command=modify_student, style="TButton")
#         modify_button.grid(row=10, columnspan=2, pady=10)
#
#     def view_records(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM students")
#         students = cursor.fetchall()
#         conn.close()
#
#         records_window = tk.Toplevel(self)
#         records_window.title("Student Records")
#
#         table = ttk.Treeview(records_window, columns=("ID", "Student ID", "Name", "Grade", "Schedule"), show="headings")
#         table.heading("ID", text="ID")
#         table.heading("Student ID", text="Student ID")
#         table.heading("Name", text="Name")
#         table.heading("Grade", text="Grade")
#         table.heading("Schedule", text="Schedule")
#         table.pack(fill="both", expand=True)
#
#         for student in students:
#             table.insert("", "end", values=student)
#
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
#     def register_complaint(self):
#         complaint = simpledialog.askstring("Register Complaint", "Enter your complaint:")
#         if complaint:
#             messagebox.showinfo("Complaint Registered", "Your complaint has been registered.")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()





# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("1000x700")
#         self.configure(bg="#e0f7fa")
#         self.current_user = None
#         self.init_db()
#         self.create_menu()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def create_menu(self):
#         menubar = tk.Menu(self)
#         self.config(menu=menubar)
#
#         # Creating File Menu
#         file_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="File", menu=file_menu)
#         file_menu.add_command(label="Home", command=self.show_login)
#         file_menu.add_command(label="Exit", command=self.quit)
#
#         # Creating Help Menu
#         help_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="Help", menu=help_menu)
#         help_menu.add_command(label="About", command=self.show_about)
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login, style="TButton")
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register, style="TButton")
#         register_button.grid(row=3, columnspan=2)
#
#         self.style = ttk.Style(self)
#         self.style.configure("TButton", padding=6, relief="flat", background="#008CBA", foreground="white")
#         self.style.configure("TButton", font=("Arial", 12))
#         self.style.map("TButton", background=[('active', '#008CBA')])
#
#         self.style.configure("TEntry", font=("Arial", 12))
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):", background="#ffeb3b", font=("Arial", 12))
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register, style="TButton")
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2, style="TFrame")
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students, style="TButton")
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records, style="TButton")
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin, style="TButton")
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification, style="TButton")
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement, style="TButton")
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=10)
#
#     def manage_students(self):
#         # Implementation of adding, modifying, and deleting students
#         pass
#
#     def view_records(self):
#         # Implementation of viewing records
#         pass
#
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
#     def show_about(self):
#         messagebox.showinfo("About", "This is a Student Management System built with Python and Tkinter.")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()


# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# class StudentManagementSystem(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Student Management System")
#         self.geometry("1000x700")
#         self.configure(bg="#e0f7fa")
#         self.current_user = None
#         self.init_db()
#         self.create_menu()
#         self.show_login()
#
#     def init_db(self):
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 username TEXT NOT NULL,
#                 password TEXT NOT NULL,
#                 role TEXT NOT NULL
#             )
#         ''')
#         cursor.execute('''
#             CREATE TABLE IF NOT EXISTS students (
#                 id INTEGER PRIMARY KEY,
#                 student_id TEXT NOT NULL,
#                 name TEXT NOT NULL,
#                 grade TEXT NOT NULL,
#                 schedule TEXT NOT NULL
#             )
#         ''')
#         cursor.execute("SELECT COUNT(*) FROM users")
#         count = cursor.fetchone()[0]
#         if count == 0:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
#             cursor.execute("INSERT INTO users (username, password, role) VALUES ('student', 'student123', 'student')")
#         conn.commit()
#         conn.close()
#
#     def create_menu(self):
#         menubar = tk.Menu(self)
#         self.config(menu=menubar)
#
#         # Creating File Menu
#         file_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="File", menu=file_menu)
#         file_menu.add_command(label="Home", command=self.show_login)
#         file_menu.add_command(label="Exit", command=self.quit)
#
#         # Creating Help Menu
#         help_menu = tk.Menu(menubar, tearoff=0)
#         menubar.add_cascade(label="Help", menu=help_menu)
#         help_menu.add_command(label="About", command=self.show_about)
#
#     def show_login(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.login_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.login_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.username_entry = ttk.Entry(self.login_frame)
#         self.username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.login_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.password_entry = ttk.Entry(self.login_frame, show="*")
#         self.password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         # Button styling for simple green color and black text
#         self.style = ttk.Style(self)
#         self.style.configure("TButton", padding=6, relief="flat", background="#4CAF50", foreground="black", font=("Arial", 12))
#
#         login_button = ttk.Button(self.login_frame, text="Login", command=self.login, style="TButton")
#         login_button.grid(row=2, columnspan=2, pady=20)
#
#         register_button = ttk.Button(self.login_frame, text="Register", command=self.show_register, style="TButton")
#         register_button.grid(row=3, columnspan=2)
#
#     def show_register(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.register_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.register_frame.pack(padx=10, pady=10, expand=True)
#
#         username_label = ttk.Label(self.register_frame, text="Username:", background="#ffeb3b", font=("Arial", 12))
#         username_label.grid(row=0, column=0, pady=5, sticky="w")
#
#         self.register_username_entry = ttk.Entry(self.register_frame)
#         self.register_username_entry.grid(row=0, column=1, pady=5, padx=10)
#
#         password_label = ttk.Label(self.register_frame, text="Password:", background="#ffeb3b", font=("Arial", 12))
#         password_label.grid(row=1, column=0, pady=5, sticky="w")
#
#         self.register_password_entry = ttk.Entry(self.register_frame, show="*")
#         self.register_password_entry.grid(row=1, column=1, pady=5, padx=10)
#
#         role_label = ttk.Label(self.register_frame, text="Role (admin/student):", background="#ffeb3b", font=("Arial", 12))
#         role_label.grid(row=2, column=0, pady=5, sticky="w")
#
#         self.role_entry = ttk.Entry(self.register_frame)
#         self.role_entry.grid(row=2, column=1, pady=5, padx=10)
#
#         register_button = ttk.Button(self.register_frame, text="Register", command=self.register, style="TButton")
#         register_button.grid(row=3, columnspan=2, pady=20)
#
#         back_button = ttk.Button(self.register_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=5)
#
#     def register(self):
#         username = self.register_username_entry.get()
#         password = self.register_password_entry.get()
#         role = self.role_entry.get()
#
#         if not username or not password or not role:
#             messagebox.showerror("Error", "All fields are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=?", (username,))
#         existing_user = cursor.fetchone()
#
#         if existing_user:
#             messagebox.showerror("Error", "Username already exists.")
#         else:
#             cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
#                            (username, password, role))
#             conn.commit()
#             messagebox.showinfo("Success", "Registration successful!")
#             self.show_login()
#
#         conn.close()
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Username and password are required.")
#             return
#
#         conn = sqlite3.connect("student_management.db")
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         user = cursor.fetchone()
#         conn.close()
#
#         if user:
#             self.current_user = user
#             self.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password.")
#
#     def show_dashboard(self):
#         for widget in self.winfo_children():
#             widget.destroy()
#
#         self.dashboard_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         self.dashboard_frame.pack(padx=10, pady=10, expand=True)
#
#         welcome_label = ttk.Label(self.dashboard_frame, text=f"Welcome, {self.current_user[1]}!", font=("Arial", 16))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         if self.current_user[3] == "admin":
#             manage_students_button = ttk.Button(self.dashboard_frame, text="Manage Students", command=self.manage_students, style="TButton")
#             manage_students_button.grid(row=1, columnspan=2, pady=10)
#
#             view_records_button = ttk.Button(self.dashboard_frame, text="View Records", command=self.view_records, style="TButton")
#             view_records_button.grid(row=2, columnspan=2, pady=10)
#
#         else:
#             contact_admin_button = ttk.Button(self.dashboard_frame, text="Contact Admin", command=self.contact_admin, style="TButton")
#             contact_admin_button.grid(row=1, columnspan=2, pady=10)
#
#             request_modification_button = ttk.Button(self.dashboard_frame, text="Request Data Modification", command=self.request_modification, style="TButton")
#             request_modification_button.grid(row=2, columnspan=2, pady=10)
#
#             view_ad_button = ttk.Button(self.dashboard_frame, text="View Advertisement", command=self.view_advertisement, style="TButton")
#             view_ad_button.grid(row=3, columnspan=2, pady=10)
#
#         back_button = ttk.Button(self.dashboard_frame, text="Back", command=self.show_login, style="TButton")
#         back_button.grid(row=4, columnspan=2, pady=10)
#
#     def manage_students(self):
#         pass
#
#     def view_records(self):
#         pass
#     def contact_admin(self):
#         message = simpledialog.askstring("Contact Admin", "Enter your message to the admin:")
#         if message:
#             messagebox.showinfo("Message Sent", "Your message has been sent to the admin.")
#
#     def request_modification(self):
#         request = simpledialog.askstring("Request Modification", "Enter your request to modify data:")
#         if request:
#             messagebox.showinfo("Request Sent", "Your modification request has been sent to the admin.")
#
#     def view_advertisement(self):
#         messagebox.showinfo("Advertisement", "This is an advertisement for our new course offerings!")
#
#     def show_about(self):
#         messagebox.showinfo("About", "This is a Student Management System built with Python and Tkinter.")
#
# if __name__ == "__main__":
#     app = StudentManagementSystem()
#     app.mainloop()



















# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
#
# # Store registered users in memory (for simplicity)
# users_db = {}
#
# # Login Page Class
# class LoginPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#
#         self.title("Student Management System - Login")
#         self.geometry("400x500")
#         self.configure(bg="#2F4F4F")  # Dim slate blue background for the window
#         self.create_login_page()
#
#     def create_login_page(self):
#         # Create a Style object to customize button appearance
#         style = ttk.Style()
#         style.configure("GreenButton.TButton",
#                         background="#4CAF50",  # Dim green
#                         foreground="black",
#                         font=("Arial", 14, "bold"))
#
#         # Outer frame (light slate gray background with lighter border)
#         outer_frame = tk.Frame(self, bg="#4B8C8C")  # Lighter slate blue background
#         outer_frame.pack(padx=0, pady=0, expand=True, fill="both")
#
#         # Content frame (lighter slate gray with black border)
#         content_frame = tk.Frame(outer_frame, bg="#A9A9A9", bd=3, relief="solid")  # Lighter gray content frame
#         content_frame.pack(padx=50, pady=50, expand=True, fill="both")
#
#         # Title Text
#         welcome_label = tk.Label(content_frame, text="Welcome to Our System", font=("Arial", 20, "bold"), bg="#A9A9A9",
#                                  fg="black")
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Username Label and Entry
#         username_label = tk.Label(content_frame, text="Username:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         username_label.grid(row=1, column=0, pady=10, sticky="w", padx=10)
#         self.username_entry = ttk.Entry(content_frame, font=("Arial", 14))
#         self.username_entry.grid(row=1, column=1, pady=10, padx=10)
#
#         # Password Label and Entry
#         password_label = tk.Label(content_frame, text="Password:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         password_label.grid(row=2, column=0, pady=10, sticky="w", padx=10)
#         self.password_entry = ttk.Entry(content_frame, show="*", font=("Arial", 14))
#         self.password_entry.grid(row=2, column=1, pady=10, padx=10)
#
#         # Role Selection Label and Combobox
#         role_label = tk.Label(content_frame, text="Select Role:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         role_label.grid(row=3, column=0, pady=10, sticky="w", padx=10)
#
#         self.role_combobox = ttk.Combobox(content_frame, values=["Admin", "Student"], state="readonly",
#                                           font=("Arial", 14))
#         self.role_combobox.set("Student")  # Default role
#         self.role_combobox.grid(row=3, column=1, pady=10, padx=10)
#
#         # Login Button (dim green)
#         login_button = ttk.Button(content_frame, text="Login", command=self.login, style="GreenButton.TButton")
#         login_button.grid(row=4, columnspan=2, pady=20)
#
#         # "New user?" label and Register Button (dim green)
#         new_user_label = tk.Label(content_frame, text="New user? Please register first", bg="#A9A9A9", fg="black",
#                                   font=("Arial", 14))
#         new_user_label.grid(row=5, columnspan=2, pady=5)
#
#         register_button = ttk.Button(content_frame, text="Register", command=self.register, style="GreenButton.TButton")
#         register_button.grid(row=6, columnspan=2, pady=5)
#
#         # Advertisement Text
#         advertisement_label = tk.Label(self, text="Most trusted management system", font=("Arial", 12, "italic"),
#                                        bg="#2F4F4F", fg="black")
#         advertisement_label.pack(side="bottom", pady=10)
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#         role = self.role_combobox.get()
#
#         # Check if the user is registered
#         if username in users_db and users_db[username]['password'] == password and users_db[username]['role'] == role:
#             messagebox.showinfo("Login Successful", "Welcome to the system!")
#             self.destroy()  # Close the login page
#             self.open_student_interface(username)  # Open the student interface with the logged-in username
#         else:
#             messagebox.showerror("Login Failed", "Invalid credentials. Please try again.")
#
#     def register(self):
#         self.destroy()  # Close the login page
#         self.open_registration_page()
#
#     def open_registration_page(self):
#         registration_page = RegistrationPage()
#         registration_page.mainloop()
#
#     def open_student_interface(self, username):
#         # After login, create and show the student interface
#         student_interface = StudentInterface(username)
#         student_interface.mainloop()
#
#
# # Registration Page Class
# class RegistrationPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#
#         self.title("Register as Student or Admin")
#         self.geometry("400x500")
#         self.configure(bg="#2F4F4F")  # Dim slate blue background
#         self.create_registration_page()
#
#     def create_registration_page(self):
#         # Outer frame (light slate gray background with lighter border)
#         outer_frame = tk.Frame(self, bg="#4B8C8C")  # Lighter slate blue background
#         outer_frame.pack(padx=0, pady=0, expand=True, fill="both")
#
#         # Content frame (lighter slate gray with black border)
#         content_frame = tk.Frame(outer_frame, bg="#A9A9A9", bd=3, relief="solid")
#         content_frame.pack(padx=50, pady=50, expand=True, fill="both")
#
#         # Title Text
#         welcome_label = tk.Label(content_frame, text="Register a New User", font=("Arial", 20, "bold"), bg="#A9A9A9",
#                                  fg="black")
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Username Label and Entry
#         username_label = tk.Label(content_frame, text="Username:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         username_label.grid(row=1, column=0, pady=10, sticky="w", padx=10)
#         self.username_entry = ttk.Entry(content_frame, font=("Arial", 14))
#         self.username_entry.grid(row=1, column=1, pady=10, padx=10)
#
#         # Password Label and Entry
#         password_label = tk.Label(content_frame, text="Password:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         password_label.grid(row=2, column=0, pady=10, sticky="w", padx=10)
#         self.password_entry = ttk.Entry(content_frame, show="*", font=("Arial", 14))
#         self.password_entry.grid(row=2, column=1, pady=10, padx=10)
#
#         # Role Selection Label and Combobox
#         role_label = tk.Label(content_frame, text="Select Role:", bg="#A9A9A9", fg="black", font=("Arial", 14))
#         role_label.grid(row=3, column=0, pady=10, sticky="w", padx=10)
#
#         self.role_combobox = ttk.Combobox(content_frame, values=["Admin", "Student"], state="readonly", font=("Arial", 14))
#         self.role_combobox.set("Student")  # Default role
#         self.role_combobox.grid(row=3, column=1, pady=10, padx=10)
#
#         # Register Button (dim green)
#         register_button = ttk.Button(content_frame, text="Register", command=self.register_user, style="GreenButton.TButton")
#         register_button.grid(row=4, columnspan=2, pady=20)
#
#         # Back Button
#         back_button = ttk.Button(content_frame, text="Back to Login", command=self.back_to_login, style="BackButton.TButton")
#         back_button.grid(row=5, columnspan=2, pady=5)
#
#         # Button Styling
#         style = ttk.Style()
#         style.configure("BackButton.TButton", background="brown", foreground="black", font=("Arial", 14), padding=10)
#
#     def register_user(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#         role = self.role_combobox.get()
#
#         if username in users_db:
#             messagebox.showerror("Registration Failed", "Username already exists!")
#         else:
#             users_db[username] = {'password': password, 'role': role}
#             messagebox.showinfo("Registration Successful", "You have successfully registered!")
#             self.destroy()
#             login_page = LoginPage()
#             login_page.mainloop()
#
#     def back_to_login(self):
#         self.destroy()
#         login_page = LoginPage()
#         login_page.mainloop()
#
#
# # Student Interface Class
# class StudentInterface(tk.Tk):
#     def __init__(self, username):
#         super().__init__()
#
#         self.username = username
#         self.title("Student Interface")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")  # Light blue background
#
#         self.create_student_page()
#
#     def create_student_page(self):
#         student_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         student_frame.pack(expand=True, padx=50, pady=50)
#
#         style = ttk.Style()
#         style.configure("StudentPage.TFrame", background="#FFFFE0")  # Light yellow background
#         student_frame.config(style="StudentPage.TFrame")
#
#         welcome_label = ttk.Label(student_frame, text=f"Welcome, {self.username}!", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Buttons
#         student_info_button = ttk.Button(student_frame, text="Student Info", command=self.student_info, width=25)
#         student_info_button.grid(row=1, columnspan=2, pady=10)
#
#         request_callback_button = ttk.Button(student_frame, text="Request Callback", command=self.request_callback, width=25)
#         request_callback_button.grid(row=2, columnspan=2, pady=10)
#
#         apply_services_button = ttk.Button(student_frame, text="Apply for Services", command=self.apply_services, width=25)
#         apply_services_button.grid(row=3, columnspan=2, pady=10)
#
#         # Contact Admin Button (fully orange)
#         contact_admin_button = ttk.Button(student_frame, text="Contact Admin", command=self.contact_admin, width=25, style="Orange.TButton")
#         contact_admin_button.grid(row=4, columnspan=2, pady=10)
#
#         # Back Button (fully brown)
#         back_button = ttk.Button(student_frame, text="Back to Login", command=self.back_to_login, style="Brown.TButton")
#         back_button.grid(row=5, columnspan=2, pady=20)
#
#         # Button Styling
#         style.configure("Orange.TButton", background="orange", foreground="black", font=("Arial", 14), padding=10)
#         style.configure("Brown.TButton", background="brown", foreground="black", font=("Arial", 14), padding=10)
#
#     def student_info(self):
#         self.destroy()
#         student_info_page = StudentInfoPage(self.username)
#         student_info_page.mainloop()
#
#     def request_callback(self):
#         phone_number = simpledialog.askstring("Phone Number", "Please enter your 10-digit phone number:")
#
#         if phone_number and len(phone_number) == 10 and phone_number.isdigit():
#             messagebox.showinfo("Request Callback", "Thank you for your patience, our team will call you soon.")
#         else:
#             messagebox.showerror("Invalid Number", "Please enter a valid 10-digit phone number.")
#
#     def apply_services(self):
#         messagebox.showinfo("Apply for Services", "You have successfully applied for services.")
#
#     def contact_admin(self):
#         messagebox.showinfo("Contact Admin", "We have shared your details with the admin. They will get to you soon!")
#
#     def back_to_login(self):
#         self.destroy()
#         login_page = LoginPage()
#         login_page.mainloop()
#
#
# # Student Info Interface
# class StudentInfoPage(tk.Tk):
#     def __init__(self, username):
#         super().__init__()
#
#         self.username = username
#         self.title("Student Info")
#         self.geometry("1000x700")
#         self.configure(bg="#FFA07A")  # Light orange background
#
#         self.create_student_info_page()
#
#     def create_student_info_page(self):
#         student_info_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         # breadcrumb_label = tk.Label(self, text="Home > Student Info > Apply for Enrollment", font=("Arial", 12),
#         #                             bg="#ADD8E6")
#         # breadcrumb_label.pack(pady=10)
#
#         student_info_frame.pack(expand=True, padx=50, pady=50)
#
#         # Title Label
#         welcome_label = ttk.Label(student_info_frame, text=f"Student Information - {self.username}", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Academic Excellence Table (left column)
#         academic_excellence = [
#             ("Consistently achieving high grades in all subjects.",),
#             ("Scored in the top 5% in national academic exams.",),
#             ("Special recognition in mathematics and science.",),
#             ("Winner of the national science fair.",),
#             ("Top scorer in regional math Olympiad.",)
#         ]
#
#         # Sports Excellence Table (right column)
#         sports_excellence = [
#             ("Member of the district-level football team.",),
#             ("Awarded 'Best Debater' in the regional competition.",),
#             ("Winner of multiple inter-school sports tournaments.",),
#             ("Regional chess champion.",),
#             ("Represented school in state-level athletics.",)
#         ]
#
#         # Create two separate tables for academic and sports excellence
#         self.create_table(student_info_frame, "Academic Excellence", academic_excellence, 1, 0)
#         self.create_table(student_info_frame, "Sports & Co-curricular Excellence", sports_excellence, 1, 3)
#
#         # Enrollment Option
#         enroll_label = ttk.Label(self, text="Want to be a part of our community? Apply for enrollment now!",
#                                  font=("Arial", 14, "bold"))
#         enroll_label.pack(pady=10)
#
#         apply_button = ttk.Button(self, text="Apply for Enrollment", command=self.apply_enrollment, style="Orange.
#         width=20) apply_button.pack(pady=10)
#
#     def create_table(self, parent_frame, title, data, row_start, column_start):
#         table_label = ttk.Label(parent_frame, text=title, font=("Arial", 14, "bold"))
#         table_label.grid(row=row_start, column=column_start, columnspan=2, pady=10)
#
#         # Creating the table-like structure with labels
#         for i, (text,) in enumerate(data, start=row_start+1):
#             label = ttk.Label(parent_frame, text=f"- {text}", font=("Arial", 12), width=50, anchor="center", relief="solid", padding=5)
#             label.grid(row=i, column=column_start, sticky="w", padx=20)
#
#     def apply_enrollment(self):
#         messagebox.showinfo("Enrollment", "Nice, we have shared your details with our team, they will contact you soon!")
#         self.back_to_login()
#
#     def back_to_login(self):
#         self.destroy()
#         login_page = LoginPage()
#         login_page.mainloop()
#
#
# # Run the application
# if __name__ == "__main__":
#     app = LoginPage()
#     app.mainloop()










'''admin interface'''
# import tkinter as tk
# from tkinter import ttk, messagebox, simpledialog
# import json
# import os
#
# # Store registered users in memory (for simplicity)
# users_db = {}
# student_data_db = {}
#
# # Admin Interface Class
# class AdminInterface(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Admin Interface")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")  # Light blue background
#         self.create_admin_page()
#
#     def create_admin_page(self):
#         admin_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         admin_frame.pack(expand=True, padx=50, pady=50)
#
#         style = ttk.Style()
#         style.configure("AdminPage.TFrame", background="#FFFFE0")  # Light yellow background
#         admin_frame.config(style="AdminPage.TFrame")
#
#         welcome_label = ttk.Label(admin_frame, text="Welcome Admin!", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Buttons for managing users, students, and reports
#         manage_users_button = ttk.Button(admin_frame, text="Manage Users", command=self.manage_users, width=25)
#         manage_users_button.grid(row=1, columnspan=2, pady=10)
#
#         manage_students_button = ttk.Button(admin_frame, text="Manage Students", command=self.manage_students, width=25)
#         manage_students_button.grid(row=2, columnspan=2, pady=10)
#
#         view_reports_button = ttk.Button(admin_frame, text="Generate Reports", command=self.generate_reports, width=25)
#         view_reports_button.grid(row=3, columnspan=2, pady=10)
#
#         system_settings_button = ttk.Button(admin_frame, text="System Settings", command=self.system_settings, width=25)
#         system_settings_button.grid(row=4, columnspan=2, pady=10)
#
#         send_notifications_button = ttk.Button(admin_frame, text="Send Notifications", command=self.send_notifications, width=25)
#         send_notifications_button.grid(row=5, columnspan=2, pady=10)
#
#         # Back Button (fully brown)
#         back_button = ttk.Button(admin_frame, text="Logout", command=self.logout, width=25, style="Brown.TButton")
#         back_button.grid(row=6, columnspan=2, pady=20)
#
#         style.configure("Brown.TButton", background="brown", foreground="black", font=("Arial", 14), padding=10)
#
#     def manage_users(self):
#         self.destroy()
#         manage_users_page = ManageUsersPage()
#         manage_users_page.mainloop()
#
#     def manage_students(self):
#         self.destroy()
#         manage_students_page = ManageStudentsPage()
#         manage_students_page.mainloop()
#
#     def generate_reports(self):
#         self.destroy()
#         generate_reports_page = GenerateReportsPage()
#         generate_reports_page.mainloop()
#
#     def system_settings(self):
#         self.destroy()
#         system_settings_page = SystemSettingsPage()
#         system_settings_page.mainloop()
#
#     def send_notifications(self):
#         self.destroy()
#         send_notifications_page = SendNotificationsPage()
#         send_notifications_page.mainloop()
#
#     def logout(self):
#         self.destroy()
#         login_page = LoginPage()
#         login_page.mainloop()
#
#
# # Manage Users Page (For Admin)
# class ManageUsersPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Manage Users")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_manage_users_page()
#
#     def create_manage_users_page(self):
#         user_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         user_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(user_frame, text="Manage Users", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # List of Users (for example purposes, you could load this from a file or DB)
#         self.user_listbox = tk.Listbox(user_frame, height=15, width=50)
#         self.user_listbox.grid(row=1, column=0, columnspan=2, pady=10)
#
#         self.populate_user_list()
#
#         # Button to Deactivate/Activate Users
#         deactivate_button = ttk.Button(user_frame, text="Deactivate/Activate", command=self.toggle_user_status, width=25)
#         deactivate_button.grid(row=2, columnspan=2, pady=10)
#
#         # Button to Back to Admin Interface
#         back_button = ttk.Button(user_frame, text="Back to Admin", command=self.back_to_admin, width=25)
#         back_button.grid(row=3, columnspan=2, pady=10)
#
#     def populate_user_list(self):
#         """Populate the listbox with user data"""
#         self.user_listbox.delete(0, tk.END)  # Clear the listbox
#         for username, details in users_db.items():
#             self.user_listbox.insert(tk.END, f"{username} - {details['role']}")
#
#     def toggle_user_status(self):
#         """Activate or Deactivate the selected user"""
#         try:
#             selected_user = self.user_listbox.get(self.user_listbox.curselection())
#             username = selected_user.split(" ")[0]
#
#             # Toggle user status between active and inactive
#             if users_db[username]['role'] == 'Admin':
#                 messagebox.showinfo("Admin Status", "Admins cannot be deactivated.")
#             else:
#                 if users_db[username]['status'] == "Active":
#                     users_db[username]['status'] = "Inactive"
#                     messagebox.showinfo("User Status", f"{username} has been deactivated.")
#                 else:
#                     users_db[username]['status'] = "Active"
#                     messagebox.showinfo("User Status", f"{username} has been activated.")
#
#                 self.populate_user_list()
#
#         except IndexError:
#             messagebox.showerror("Selection Error", "Please select a user to toggle.")
#
#     def back_to_admin(self):
#         self.destroy()
#         admin_interface = AdminInterface()
#         admin_interface.mainloop()
#
#
# # Manage Students Page (For Admin)
# class ManageStudentsPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Manage Students")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_manage_students_page()
#
#     def create_manage_students_page(self):
#         student_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         student_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(student_frame, text="Manage Students Information", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # List of Students (for example purposes, you could load this from a file or DB)
#         self.student_listbox = tk.Listbox(student_frame, height=15, width=50)
#         self.student_listbox.grid(row=1, column=0, columnspan=2, pady=10)
#
#         self.populate_student_list()
#
#         # Button to Edit Student Info
#         edit_button = ttk.Button(student_frame, text="Edit Student Info", command=self.edit_student_info, width=25)
#         edit_button.grid(row=2, columnspan=2, pady=10)
#
#         # Button to Back to Admin Interface
#         back_button = ttk.Button(student_frame, text="Back to Admin", command=self.back_to_admin, width=25)
#         back_button.grid(row=3, columnspan=2, pady=10)
#
#     def populate_student_list(self):
#         """Populate the listbox with student data"""
#         self.student_listbox.delete(0, tk.END)  # Clear the listbox
#         for username, details in student_data_db.items():
#             self.student_listbox.insert(tk.END, f"{username} - {details['academic']}")
#
#     def edit_student_info(self):
#         """Edit selected student info"""
#         try:
#             selected_student = self.student_listbox.get(self.student_listbox.curselection())
#             username = selected_student.split(" ")[0]
#
#             # For now, just an example to edit academic details
#             new_academic = simpledialog.askstring("Edit Academic Info", f"Enter new academic details for {username}:")
#             if new_academic:
#                 student_data_db[username]['academic'] = new_academic
#                 messagebox.showinfo("Updated Info", f"Academic details updated for {username}.")
#                 self.populate_student_list()
#
#         except IndexError:
#             messagebox.showerror("Selection Error", "Please select a student to edit.")
#
#     def back_to_admin(self):
#         self.destroy()
#         admin_interface = AdminInterface()
#         admin_interface.mainloop()
#
#
# # Generate Reports Page (For Admin)
# class GenerateReportsPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Generate Reports")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_generate_reports_page()
#
#     def create_generate_reports_page(self):
#         report_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         report_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(report_frame, text="Generate Reports", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Button to Generate Academic Reports
#         academic_report_button = ttk.Button(report_frame, text="Generate Academic Report", command=self.generate_academic_report, width=30)
#         academic_report_button.grid(row=1, columnspan=2, pady=10)
#
#         # Button to Generate Activity Reports
#         activity_report_button = ttk.Button(report_frame, text="Generate Activity Report", command=self.generate_activity_report, width=30)
#         activity_report_button.grid(row=2, columnspan=2, pady=10)
#
#         # Button to Back to Admin Interface
#         back_button = ttk.Button(report_frame, text="Back to Admin", command=self.back_to_admin, width=30)
#         back_button.grid(row=3, columnspan=2, pady=20)
#
#     def generate_academic_report(self):
#         report = "\n".join([f"{username}: {data['academic']}" for username, data in student_data_db.items()])
#         messagebox.showinfo("Academic Report", report)
#
#     def generate_activity_report(self):
#         report = "\n".join([f"{username}: {data['activities']}" for username, data in student_data_db.items()])
#         messagebox.showinfo("Activity Report", report)
#
#     def back_to_admin(self):
#         self.destroy()
#         admin_interface = AdminInterface()
#         admin_interface.mainloop()
#
#
# # System Settings Page (For Admin)
# class SystemSettingsPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("System Settings")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_system_settings_page()
#
#     def create_system_settings_page(self):
#         settings_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         settings_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(settings_frame, text="System Settings", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Button to Backup Data
#         backup_button = ttk.Button(settings_frame, text="Backup Data", command=self.backup_data, width=30)
#         backup_button.grid(row=1, columnspan=2, pady=10)
#
#         # Button to Restore Data
#         restore_button = ttk.Button(settings_frame, text="Restore Data", command=self.restore_data, width=30)
#         restore_button.grid(row=2, columnspan=2, pady=10)
#
#         # Button to Back to Admin Interface
#         back_button = ttk.Button(settings_frame, text="Back to Admin", command=self.back_to_admin, width=30)
#         back_button.grid(row=3, columnspan=2, pady=20)
#
#     def backup_data(self):
#         with open('backup_users.json', 'w') as user_file, open('backup_students.json', 'w') as student_file:
#             json.dump(users_db, user_file)
#             json.dump(student_data_db, student_file)
#         messagebox.showinfo("Backup", "System data has been backed up successfully!")
#
#     def restore_data(self):
#         if os.path.exists('backup_users.json') and os.path.exists('backup_students.json'):
#             with open('backup_users.json', 'r') as user_file, open('backup_students.json', 'r') as student_file:
#                 global users_db, student_data_db
#                 users_db = json.load(user_file)
#                 student_data_db = json.load(student_file)
#             messagebox.showinfo("Restore", "System data has been restored successfully!")
#         else:
#             messagebox.showerror("Error", "Backup files not found.")
#
#     def back_to_admin(self):
#         self.destroy()
#         admin_interface = AdminInterface()
#         admin_interface.mainloop()
#
#
# # Send Notifications Page (For Admin)
# class SendNotificationsPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Send Notifications")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_send_notifications_page()
#
#     def create_send_notifications_page(self):
#         notification_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         notification_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(notification_frame, text="Send Notifications", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Text box to enter message
#         self.message_text = tk.Text(notification_frame, width=50, height=10)
#         self.message_text.grid(row=1, columnspan=2, pady=10)
#
#         # Button to Send Message
#         send_button = ttk.Button(notification_frame, text="Send Message", command=self.send_message, width=25)
#         send_button.grid(row=2, columnspan=2, pady=10)
#
#         # Button to Back to Admin Interface
#         back_button = ttk.Button(notification_frame, text="Back to Admin", command=self.back_to_admin, width=25)
#         back_button.grid(row=3, columnspan=2, pady=20)
#
#     def send_message(self):
#         message = self.message_text.get("1.0", tk.END)
#         if message.strip() != "":
#             messagebox.showinfo("Message Sent", f"Notification sent to all users!\n\n{message}")
#             self.message_text.delete("1.0", tk.END)
#         else:
#             messagebox.showerror("Input Error", "Please enter a message before sending.")
#
#     def back_to_admin(self):
#         self.destroy()
#         admin_interface = AdminInterface()
#         admin_interface.mainloop()
#
#
# # Login Page (For Admin)
# class LoginPage(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Login")
#         self.geometry("1000x700")
#         self.configure(bg="#ADD8E6")
#         self.create_login_page()
#
#     def create_login_page(self):
#         login_frame = ttk.Frame(self, padding="20", relief="solid", borderwidth=2)
#         login_frame.pack(expand=True, padx=50, pady=50)
#
#         welcome_label = ttk.Label(login_frame, text="Admin Login", font=("Arial", 18, "bold"))
#         welcome_label.grid(row=0, columnspan=2, pady=20)
#
#         # Username
#         username_label = ttk.Label(login_frame, text="Username:")
#         username_label.grid(row=1, column=0, pady=10, sticky="e")
#         self.username_entry = ttk.Entry(login_frame)
#         self.username_entry.grid(row=1, column=1, pady=10)
#
#         # Password
#         password_label = ttk.Label(login_frame, text="Password:")
#         password_label.grid(row=2, column=0, pady=10, sticky="e")
#         self.password_entry = ttk.Entry(login_frame, show="*")
#         self.password_entry.grid(row=2, column=1, pady=10)
#
#         # Login Button
#         login_button = ttk.Button(login_frame, text="Login", command=self.login, width=25)
#         login_button.grid(row=3, columnspan=2, pady=10)
#
#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#
#         if username == "admin" and password == "admin123":  # Sample credentials
#             self.destroy()
#             admin_interface = AdminInterface()
#             admin_interface.mainloop()
#         else:
#             messagebox.showerror("Login Failed", "Incorrect username or password.")
#
#
# # Create an initial set of users and student data for demo
# users_db = {
#     "admin": {"role": "Admin", "status": "Active"},
#     "john_doe": {"role": "Student", "status": "Active"}
# }
#
# student_data_db = {
#     "john_doe": {"academic": "A", "activities": "Basketball"}
# }
#
# # Start the app with the login page
# if __name__ == "__main__":
#     app = LoginPage()
#     app.mainloop()