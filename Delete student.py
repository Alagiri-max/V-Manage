import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Create the main window
window = tk.Tk()
window.title("Student Information Management")
window.state("zoomed")  # Maximize window to full screen
window.configure(bg="#F0F8FF")  # Alice Blue for a softer, clean look

# Function to connect to MySQL
def connect_db():
    return mysql.connector.connect(
        host="localhost",  
        user="root",       
        password="tiger",  
        database="vc"      
    )

# Function to delete data from the database
def delete_data():
    rollno = rollnumber_entry.get().strip()  
    application_number = application_number_entry.get().strip()

    if not rollno and not application_number:
        messagebox.showerror("Error", "Please enter either Roll Number or Application Number!")
        return

    conn = None
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM finalyear WHERE rollno = %s OR app_no = %s", (rollno, application_number))
        result = cursor.fetchone()

        if result[0] == 0:
            messagebox.showerror("Error", "No matching student record found!")
            return

        confirm = messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this student record?")
        if not confirm:
            return
        
        cursor.execute("DELETE FROM finalyear WHERE rollno = %s OR app_no = %s", (rollno, application_number))
        conn.commit()
        messagebox.showinfo("Success", "Student record deleted successfully!")

        rollnumber_entry.delete(0, 'end')
        application_number_entry.delete(0, 'end')

    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Database Error: {e}")

    finally:
        if conn and conn.is_connected():
            conn.close()

# Define font styles
label_font = ("Arial", 14, "bold")
entry_font = ("Arial", 12)
button_font = ("Arial", 14, "bold")

# Create Labels and Entry Fields with Styles
rollnumber_label = tk.Label(window, text="Roll Number:", font=label_font, bg="#F0F8FF", fg="#333333")
rollnumber_label.place(x=50, y=30)

rollnumber_entry = tk.Entry(window, font=entry_font, width=25, bd=2, relief="solid", bg="white")
rollnumber_entry.place(x=200, y=30)

application_number_label = tk.Label(window, text="Application Number:", font=label_font, bg="#F0F8FF", fg="#333333")
application_number_label.place(x=750, y=30)

application_number_entry = tk.Entry(window, font=entry_font, width=25, bd=2, relief="solid", bg="white")
application_number_entry.place(x=950, y=30)

# Delete button with Style
delete_button = tk.Button(
    window,
    text="Remove Student",
    font=button_font,
    bg="#DC3545",  # Bootstrap Red for a refined warning color
    fg="white",
    padx=10,
    pady=5,
    relief="raised",
    command=delete_data
)
delete_button.place(x=525, y=100)

# Run the application
window.mainloop()
