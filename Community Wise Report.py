import mysql.connector
import pandas as pd
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from openpyxl import load_workbook

# Database connection details
HOST = "localhost"
USER = "root"
PASSWORD = "tiger"
DATABASE = "vc"

class CommunityDataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Community Data Viewer & Exporter")
        self.root.state("zoomed")  # Maximizes the window on launch
        self.root.configure(bg="#e6f7ff")

        # Apply Styles
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 12), padding=5)
        style.configure("TLabel", background="#e6f7ff", font=("Arial", 12))
        style.configure("Treeview", font=("Arial", 12), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"))

        # Title Label
        tk.Label(root, text="Community Data Viewer", font=("Arial", 16, "bold"), bg="#e6f7ff").pack(pady=10)

        # Community Selection Frame
        top_frame = ttk.Frame(root)
        top_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(top_frame, text="Community:", font=("Arial", 12, "bold")).pack(side="left", padx=10)
        self.community_options = ["BC", "MBC", "SC", "ST", "OC"]
        self.community_combobox = ttk.Combobox(top_frame, values=self.community_options, state="readonly", font=("Arial", 12))
        self.community_combobox.pack(side="left")
        self.community_combobox.set("Select")

        # Fetch Button
        self.fetch_button = ttk.Button(top_frame, text="Fetch Data", command=self.fetch_data)
        self.fetch_button.pack(side="left", padx=10)

        # Main Frame (for Table)
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Scrollbars
        self.v_scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical")
        self.h_scrollbar = ttk.Scrollbar(self.main_frame, orient="horizontal")

        # Treeview (Table)
        self.tree = ttk.Treeview(self.main_frame, show="headings", yscrollcommand=self.v_scrollbar.set, xscrollcommand=self.h_scrollbar.set)
        
        # Configure Scrollbars
        self.v_scrollbar.config(command=self.tree.yview)
        self.h_scrollbar.config(command=self.tree.xview)

        # Pack Table and Scrollbars
        self.v_scrollbar.pack(side="right", fill="y")
        self.h_scrollbar.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)

        # Export Button
        self.export_button = ttk.Button(root, text="Export to Excel", command=self.export_to_excel, state=tk.DISABLED)
        self.export_button.pack(pady=10)

    def fetch_data(self):
        """Fetches data from MySQL based on selected community."""
        community = self.community_combobox.get()
        if community == "Select":
            messagebox.showerror("Input Error", "Please select a community!")
            return

        try:
            # Connect to MySQL
            connection = mysql.connector.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)
            cursor = connection.cursor()

            # Fetch Data Query
            query = "SELECT name, rollno, community, branch, year FROM finalyear WHERE community = %s"
            cursor.execute(query, (community,))
            results = cursor.fetchall()

            if results:
                # Convert to DataFrame & Ensure UPPERCASE
                self.df = pd.DataFrame(results, columns=["Name", "Roll No", "Community", "Department", "Year"])
                self.df = self.df.applymap(lambda x: str(x).upper() if isinstance(x, str) else x)

                # Add Serial Number (S.No)
                self.df.insert(0, "S.No", range(1, len(self.df) + 1))

                # Clear Previous Data
                self.tree.delete(*self.tree.get_children())

                # Set Columns
                self.tree["columns"] = list(self.df.columns)
                for col in self.df.columns:
                    self.tree.heading(col, text=col)
                    self.tree.column(col, anchor="center", width=140)

                # Insert Data
                for row in self.df.itertuples(index=False):
                    self.tree.insert("", "end", values=row)

                # Enable Export Button
                self.export_button["state"] = tk.NORMAL

            else:
                messagebox.showinfo("No Data", "No records found for the selected community.")

            # Close Connection
            cursor.close()
            connection.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def export_to_excel(self):
        """Exports displayed data to an Excel file."""
        if not hasattr(self, 'df') or self.df.empty:
            messagebox.showerror("Error", "No data to export!")
            return

        # Ask user for save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")],
            title="Save as"
        )

        if not file_path:
            return  # User canceled

        try:
            # Export DataFrame to Excel
            self.df.to_excel(file_path, index=False, engine="openpyxl")

            # Adjust Column Widths
            workbook = load_workbook(file_path)
            sheet = workbook.active

            for col in sheet.columns:
                max_length = 0
                col_letter = col[0].column_letter  # Get column letter
                for cell in col:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                sheet.column_dimensions[col_letter].width = max_length + 2  # Add padding

            workbook.save(file_path)
            messagebox.showinfo("Success", f"Data exported successfully to {file_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data:\n{e}")

# Run Tkinter App
if __name__ == "__main__":
    root = tk.Tk()
    app = CommunityDataApp(root)
    root.mainloop()
