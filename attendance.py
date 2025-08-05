import mysql.connector
import pandas as pd
import tkinter as tk
from tkinter import messagebox, filedialog
from tkcalendar import DateEntry  # Date picker
from datetime import datetime

# Database connection function
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Change to your MySQL username
        password="tiger",  # Change to your MySQL password
        database="vc"
    )

# Function to mark attendance
# Function to mark attendance with roll number validation
def mark_attendance():
    rollnos = entry_absent.get().strip()
    date = cal_date.get_date().strftime("%Y-%m-%d")  # Get selected date

    if not rollnos:
        messagebox.showwarning("Input Error", "Please enter roll numbers.")
        return

    db = connect_db()
    cursor = db.cursor()

    absent_students = [r.strip() for r in rollnos.split(",")]
    valid_rollnos = []
    invalid_rollnos = []

    # Check if roll numbers exist in the database
    for rollno in absent_students:
        cursor.execute("SELECT rollno FROM finalyear WHERE rollno=%s", (rollno,))
        result = cursor.fetchone()
        if result:
            valid_rollnos.append(rollno)
        else:
            invalid_rollnos.append(rollno)

    # Show warning for invalid roll numbers
    if invalid_rollnos:
        messagebox.showwarning("Invalid Roll Numbers", f"The following roll numbers do not exist:\n{', '.join(invalid_rollnos)}")

    # Mark attendance for valid roll numbers
    for rollno in valid_rollnos:
        query = "UPDATE finalyear SET status='Absent', date=%s WHERE rollno=%s"
        cursor.execute(query, (date, rollno))

    db.commit()
    cursor.close()
    db.close()

    messagebox.showinfo("Success", f"Attendance marked successfully for {len(valid_rollnos)} students!")
    entry_absent.delete(0, tk.END)


def generate_report():
    date = cal_date.get_date().strftime("%Y-%m-%d")  # Get selected date
    db = connect_db()
    query = "SELECT rollno, name, year, academic_year, date, status FROM finalyear WHERE status='Absent' AND date=%s"

    df = pd.read_sql(query, db, params=(date,))
    db.close()

    if df.empty:
        messagebox.showinfo("No Data", f"No attendance records found for {date}.")
        return

    # Show absent roll numbers in a popup before saving
    absent_rolls = "\n".join(df["rollno"].tolist())
    messagebox.showinfo("Absent Students", f"Absent Roll Numbers on {date}:\n{absent_rolls}")

    # Ask user where to save the file
    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        initialfile=f"Attendance_Report_{date}.xlsx",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    if file_path:
        # Ensure the date is properly formatted
        df["date"] = pd.to_datetime(df["date"]).dt.strftime('%Y-%m-%d')

        # Save to Excel with proper formatting
        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            df.to_excel(writer, index=False)
            worksheet = writer.sheets['Sheet1']
            
            # Format the Date Column in Excel
            for cell in worksheet["E"]:  # Assuming 'E' is the date column
                if cell.row > 1:  # Skip header row
                    cell.number_format = 'YYYY-MM-DD'

        messagebox.showinfo("Report Generated", f"Attendance report saved at:\n{file_path}")

def delete_attendance():
    rollno = entry_delete.get().strip()
    date = cal_date.get_date().strftime("%Y-%m-%d")  # Get selected date

    if not rollno:
        messagebox.showwarning("Input Error", "Please enter a Roll Number.")
        return

    db = connect_db()
    cursor = db.cursor()

    # Check if the roll number exists and is marked as absent on the selected date
    query_check = "SELECT * FROM finalyear WHERE rollno=%s AND date=%s AND status='Absent'"
    cursor.execute(query_check, (rollno, date))
    result = cursor.fetchone()

    if not result:
        messagebox.showwarning("Not Found", f"Roll Number {rollno} was not marked absent on {date}.")
    else:
        # Delete the attendance record
        query_delete = "UPDATE finalyear SET status=NULL, date=NULL WHERE rollno=%s AND date=%s"
        cursor.execute(query_delete, (rollno, date))
        db.commit()
        messagebox.showinfo("Success", f"Attendance record for Roll Number {rollno} on {date} deleted successfully!")

    cursor.close()
    db.close()
    entry_delete.delete(0, tk.END)


# Create the GUI window
root = tk.Tk()
root.title("V-Manage Attendance System")
root.state("zoomed")  # Fullscreen mode
root.configure(bg="#DFF6FF")

# Font settings
HEADER_FONT = ("Arial", 24, "bold")
LABEL_FONT = ("Arial", 18)
ENTRY_FONT = ("Arial", 18)
BUTTON_FONT = ("Arial", 18, "bold")

# Title Label
tk.Label(root, text="V-Manage Attendance System", font=HEADER_FONT, bg="#DFF6FF").pack(pady=20)

# Mark Attendance Section
frame1 = tk.Frame(root, bg="#DFF6FF")
frame1.pack(pady=20)

tk.Label(frame1, text="Absent Roll Numbers (comma-separated):", font=LABEL_FONT, bg="#DFF6FF").grid(row=0, column=0, padx=10, pady=10)
entry_absent = tk.Entry(frame1, font=ENTRY_FONT, width=30)
entry_absent.grid(row=0, column=1, padx=20, pady=10)

tk.Label(frame1, text="Select Date:", font=LABEL_FONT, bg="#DFF6FF").grid(row=1, column=0, padx=10, pady=10)
cal_date = DateEntry(frame1, font=ENTRY_FONT, width=12, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd')
cal_date.grid(row=1, column=1, padx=10, pady=10)

tk.Button(frame1, text="Mark Attendance", command=mark_attendance, font=BUTTON_FONT, bg="#4CAF50", fg="white").grid(row=2, columnspan=2, pady=20)

# Generate Report Button
tk.Button(root, text="Generate Attendance Report", command=generate_report, font=BUTTON_FONT, bg="#2196F3", fg="white").pack(pady=20)

# Delete Attendance Record Section
frame2 = tk.Frame(root, bg="#DFF6FF")
frame2.pack(pady=20)

tk.Label(frame2, text="Roll Number to Delete:", font=LABEL_FONT, bg="#DFF6FF").grid(row=0, column=0, padx=10, pady=10)
entry_delete = tk.Entry(frame2, font=ENTRY_FONT, width=30)
entry_delete.grid(row=0, column=1, padx=10, pady=10)

tk.Button(frame2, text="Delete Attendance", command=delete_attendance, font=BUTTON_FONT, bg="#F44336", fg="white").grid(row=1, columnspan=2, pady=20)

# Run the GUI
root.mainloop()
     
