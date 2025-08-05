import tkinter as tk
import os
import subprocess
from tkinter import messagebox, Menu
from PIL import Image, ImageTk

# Global variable to track the current frame
current_frame = None

def switch_frame(new_frame):
    """Switch to a new frame, hiding the previous one automatically."""
    global current_frame
    if current_frame is not None:
        current_frame.pack_forget()  # Hide the previous frame
    current_frame = new_frame  # Update current frame
    new_frame.pack(fill="both", expand=True)

def set_bg_image(frame, image_path):
    """Set a background image for the given frame."""
    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((1500, 700), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(frame, image=bg_photo)
    bg_label.place(relwidth=1, relheight=1)
    frame.bg_photo = bg_photo  # Prevent garbage collection

def show_login_page():
    """Show the login frame."""
    switch_frame(specific_login_frame)

def verify_login():
    """Verify login credentials."""
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "123":
        open_main_application()
    else:
        messagebox.showerror("Error", "Invalid Username or Password!")

def open_main_application():
    """Show the main application dashboard."""
    main_frame = tk.Frame(root, bg="white")
    set_bg_image(main_frame, "1.jpg")
    vm_text = tk.Label(main_frame, text="V-Manage", font=("Times New Roman", 50, "bold"), fg="Blue")
    vm_text.place(relx=0.5, rely=0.25, anchor="center")
    # Create Menu Bar
    menubar = Menu(root)

    # Student Menu
    student_menu = Menu(menubar, tearoff=0)
    student_menu.add_command(label="Manage Students", command= open_student_management_frame)
    student_menu.add_command(label="Issue Certificates", command= open_certificate_management_frame)
    student_menu.add_command(label="Generate Reports", command= report_generation_frame)
    student_menu.add_command(label="Daily Attendance", command= open_attendance_frame)
    student_menu.add_command(label="Fee Maintenance", command=open_fee_frame)
    menubar.add_cascade(label="Student", menu=student_menu)

    # Staff Menu
    staff_menu = Menu(menubar, tearoff=0)
    staff_menu.add_command(label="Staff Attendance", command=open_staff_management_frame)
    staff_menu.add_command(label="Issue Certificate", command=open_staff_management_frame)
    staff_menu.add_command(label="Payroll", command=open_staff_management_frame)
    menubar.add_cascade(label="Staff", menu=staff_menu)

    # Exit Menu
    menubar.add_command(label="Exit", command=root.destroy)

    root.config(menu=menubar)
    switch_frame(main_frame)

def run_script(script_path):
    """Execute an external Python script safely."""
    if os.path.exists(script_path):
        try:
            subprocess.run(["python", script_path], check=True)
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Error", f"Error running {script_path}: {e}")
    else:
        messagebox.showerror("Error", f"Script not found: {script_path}")

def open_student_management_frame():
    """Show the Student Management Frame within the main window."""
    student_management_frame = tk.Frame(root, bg="white")
    set_bg_image(student_management_frame, "1.jpg")

    tk.Label(student_management_frame, text="Student Management", font=("Helvetica", 24, "bold")).pack(pady=20)

    button_frame = tk.Frame(student_management_frame, bg="white")
    button_frame.pack(pady=10)

    Button(button_frame, "Register Student Details", "Create Student.py", "blue")
    Button(button_frame, "Student Profile", "View student.py", "green")
    Button(button_frame, "Modify Student Details", "Update student.py", "orange")
    Button(button_frame, "Remove Student Details", "Delete student.py", "red")

    back_button = tk.Button(student_management_frame, text="Back", font=("Helvetica", 14, "bold"), bg="red", fg="white",
                            command=open_main_application)  # Back to main
    back_button.pack(pady=20)

    switch_frame(student_management_frame)



def open_certificate_management_frame():
    """Show the Certificate Management Frame."""
    certificate_management_frame = tk.Frame(root, bg="white")
    set_bg_image(certificate_management_frame, "1.jpg")

    tk.Label(certificate_management_frame, text="Provide Certificates", font=("Helvetica", 24, "bold")).pack(pady=20)

    # Create a container frame for buttons
    button_frame = tk.Frame(certificate_management_frame, bg="white")
    button_frame.pack(pady=10)  # Align buttons in a row

    # Add buttons to the row
    Button(button_frame, "Issue Conduct Certificate", "Conduct PDF.py", "blue")
    Button(button_frame, "Issue Attendance Certificate", "Attendance PDF.py", "green")
    Button(button_frame, "Issue Bonafide Certificate", "Bonafide PDF.py", "orange")

    # Small Back button at bottom-left
    back_button = tk.Button(certificate_management_frame, text="Back", font=("Helvetica", 10, "bold"), bg="red", fg="white",
                            command=open_main_application, width=8, height=1)
    back_button.place(relx=0.02, rely=0.95, anchor="sw")

    switch_frame(certificate_management_frame)


def report_generation_frame():
    """Show the Report Generation Frame."""
    report_frame = tk.Frame(root, bg="white")
    set_bg_image(report_frame, "1.jpg")

    tk.Label(report_frame, text="Report Generation", font=("Helvetica", 24, "bold")).pack(pady=20)

    # Create a container frame for buttons
    button_frame = tk.Frame(report_frame, bg="white")
    button_frame.pack(pady=10)  # Center the button frame

    # Add buttons to the row inside the container
    Button(button_frame, "Community Wise Report", "Community Wise Report.py", "blue")
    Button(button_frame, "Dept Wise Report", "Dept Wise Report.py", "green")
    Button(button_frame, "Year Wise Report", "Year Wise Report.py", "orange")
    Button(button_frame, "Total Report", "Total Report.py", "yellow")

    # Small Back button at bottom-left
    back_button = tk.Button(report_frame, text="Back", font=("Helvetica", 10, "bold"), bg="red", fg="white",
                            command=open_main_application, width=8, height=1)
    back_button.place(relx=0.02, rely=0.95, anchor="sw")

    switch_frame(report_frame)


def open_attendance_frame():
    """Show the Daily Attendance Frame."""
    attendance_frame = tk.Frame(root)
    set_bg_image(attendance_frame, "1.jpg")

    tk.Label(attendance_frame, text="DAILY ATTENDANCE", font=("Helvetica", 24, "bold")).pack(pady=20)

    # Create a container frame for buttons
    button_frame = tk.Frame(attendance_frame, bg="white")
    button_frame.pack(pady=10)  # Center the button frame

    # Add buttons in a row inside the container
    Button(button_frame, "Daily Attendance", "attendance.py", "blue")

    # Small Back button at bottom-left
    back_button = tk.Button(attendance_frame, text="Back", font=("Helvetica", 10, "bold"), bg="red", fg="white",
                            command=open_main_application, width=8, height=1)
    back_button.place(relx=0.02, rely=0.95, anchor="sw")  # Bottom-left position

    switch_frame(attendance_frame)

def open_fee_frame():
    """Show the Fee Maintenance Frame."""
    fee_frame = tk.Frame(root)  # Define the correct frame name
    set_bg_image(fee_frame, "1.jpg")  # Set background image

    tk.Label(fee_frame, text="FEE DETAILS", font=("Helvetica", 24, "bold")).pack(pady=20)

    # Create a container frame for buttons
    button_frame = tk.Frame(fee_frame, bg="white")
    button_frame.pack(pady=10)  # Center the button frame

    # Add buttons in a row inside the container
    Button(button_frame, "Fee Details", "fee2.py", "blue")
    Button(button_frame, "Pay Fee","fee.py", "Blue")

    # Small Back button at bottom-left
    back_button = tk.Button(fee_frame, text="Back", font=("Helvetica", 10, "bold"), bg="red", fg="white",
                            command=open_main_application, width=8, height=1)
    back_button.place(relx=0.02, rely=0.95, anchor="sw")  # Bottom-left position

    switch_frame(fee_frame)  # Correctly switch to the fee frame

    
def open_staff_management_frame():
    """Show the Staff Management Frame."""
    staff_frame = tk.Frame(root, bg="white")
    set_bg_image(staff_frame, "1.jpg")

    tk.Label(staff_frame, text="Staff Management", font=("Helvetica", 24, "bold")).pack(pady=20)

    back_button = tk.Button(staff_frame, text="Back", font=("Helvetica", 14, "bold"), bg="red", fg="white",
                            command=open_main_application)
    back_button.pack(pady=20, ipadx=20, ipady=10)

    switch_frame(staff_frame)

def Button(parent, text, script, color):
    """Reusable button function for different scripts."""
    btn = tk.Button(parent, text=text, font=("Helvetica", 14, "bold"), bg=color, fg="white",
                    command=lambda: run_script(script))
    btn.pack(side="left", padx=10, pady=10)  # Align buttons in a row using pack




# Create the main window
root = tk.Tk()
root.title("V-Manage")
root.state("zoomed")
icon_image = ImageTk.PhotoImage(file="logo.png")  # Ensure correct file path
root.tk.call('wm', 'iconphoto', root._w, icon_image)


# Welcome Page Frame
welcome_frame = tk.Frame(root)
set_bg_image(welcome_frame, "1.jpg")

vm_text = tk.Label(welcome_frame, text="V-Manage", font=("Times New Roman", 50, "bold"), fg="Blue")
vm_text.place(relx=0.5, rely=0.05, anchor="center")

login_button = tk.Button(welcome_frame, text="Login", font=("Helvetica", 14, "bold"), bg="blue", fg="white",
                         command=show_login_page)
login_button.place(relx=0.92, rely=0.08, anchor="sw")

switch_frame(welcome_frame)  # Start with welcome frame

# Login Frame
specific_login_frame = tk.Frame(root, bg="white")
set_bg_image(specific_login_frame, "1.jpg")

tk.Label(specific_login_frame, text="Admin Login", font=("Helvetica", 24, "bold"), fg="darkblue").pack(pady=20)

tk.Label(specific_login_frame, text="Username:", font=("Helvetica", 16), fg="black").pack()
username_entry = tk.Entry(specific_login_frame, font=("Helvetica", 14))
username_entry.pack(pady=10)

tk.Label(specific_login_frame, text="Password:", font=("Helvetica", 16), fg="black").pack()
password_entry = tk.Entry(specific_login_frame, font=("Helvetica", 14), show="*")
password_entry.pack(pady=10)

tk.Button(specific_login_frame, text="Login", font=("Helvetica", 14, "bold"), bg="green", fg="white", command=verify_login).pack(pady=20)
tk.Button(specific_login_frame, text="Back", font=("Helvetica", 14, "bold"), bg="red", fg="white", 
              command=lambda: [specific_login_frame.pack_forget(), welcome_frame.pack(fill="both", expand=True)]).pack(pady=10, ipadx=20, ipady=10)
# start the mainloop
root.mainloop()
