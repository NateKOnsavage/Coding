import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- 1. Database Management Functions (SQLite) ---

DB_NAME = 'customer_data.db'

def create_database():
    """
    Initializes the SQLite database and creates the 'customers' table.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Create the table with all required fields
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                birthday TEXT,
                email TEXT,
                phone TEXT,
                address TEXT,
                preferred_contact TEXT
            )
        ''')
        conn.commit()
    except sqlite3.Error as e:
        # Handle potential database connection/creation errors
        messagebox.showerror("Database Error", f"Error connecting to or creating database: {e}")
    finally:
        if conn:
            conn.close()

def insert_customer_data(data, root_frame):
    """
    Inserts validated customer data into the database and clears the form.
    """
    # Unpack the data tuple
    name, bday, email, phone, address, contact_pref = data

    # Simple validation for a required field
    if not name or not email:
        messagebox.showerror("Validation Error", "Name and Email are required fields.")
        return

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # SQL statement to insert data safely using placeholders (?)
        cursor.execute('''
            INSERT INTO customers (name, birthday, email, phone, address, preferred_contact)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, bday, email, phone, address, contact_pref))

        conn.commit()
        
        # Success actions: Show message and clear the form
        messagebox.showinfo("Success", "Customer information submitted and stored.")
        clear_form(root_frame)

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Failed to insert data: {e}")
    finally:
        if conn:
            conn.close()

# --- Utility Function ---

def clear_form(frame):
    """
    Clears all Entry and Combobox widgets within the given frame.
    """
    # Iterate through all widgets in the form frame
    for widget in frame.winfo_children():
        if isinstance(widget, ttk.Entry) or isinstance(widget, tk.Entry):
            widget.delete(0, tk.END)
        elif isinstance(widget, ttk.Combobox):
            widget.set('') # Clear the selected value

# --- 2. GUI Design (Tkinter) ---

def create_gui():
    """
    Designs the main application window and form.
    """
    root = tk.Tk()
    root.title("Customer Information Submission")
    root.geometry("450x380")
    root.resizable(False, False) # Fixed window size

    # Main Frame for padding and structure
    main_frame = ttk.Frame(root, padding="15")
    main_frame.pack(fill='both', expand=True)

    # Dictionary to hold Entry widget references for easy retrieval
    entry_widgets = {}
    
    # Define the fields and their labels
    fields = [
        ("Customer Name:", 'name'),
        ("Birthday (MM/DD/YYYY):", 'birthday'),
        ("Email Address:", 'email'),
        ("Phone Number:", 'phone'),
        ("Mailing Address:", 'address')
    ]

    # Create Labels and Entry Fields using a loop
    for i, (label_text, key) in enumerate(fields):
        # Label
        label = ttk.Label(main_frame, text=label_text)
        label.grid(row=i, column=0, sticky='w', padx=5, pady=5)

        # Entry Field
        entry = ttk.Entry(main_frame, width=40)
        entry.grid(row=i, column=1, sticky='ew', padx=5, pady=5)
        entry_widgets[key] = entry # Store reference

    # Preferred Contact Method (Dropdown/Combobox)
    contact_label = ttk.Label(main_frame, text="Preferred Contact:")
    contact_label.grid(row=len(fields), column=0, sticky='w', padx=5, pady=5)

    contact_methods = ['Email', 'Phone', 'Mail']
    contact_var = tk.StringVar(value=contact_methods[0]) # Default selection
    contact_dropdown = ttk.Combobox(
        main_frame,
        textvariable=contact_var,
        values=contact_methods,
        state='readonly', # Prevents custom text entry
        width=38
    )
    contact_dropdown.grid(row=len(fields), column=1, sticky='ew', padx=5, pady=5)

    # --- Submit Button and Command ---
    
    # Lambda function to gather all data and call the insertion function
    def handle_submit():
        data_to_submit = (
            entry_widgets['name'].get(),
            entry_widgets['birthday'].get(),
            entry_widgets['email'].get(),
            entry_widgets['phone'].get(),
            entry_widgets['address'].get(),
            contact_var.get()
        )
        insert_customer_data(data_to_submit, main_frame)

    submit_btn = ttk.Button(
        main_frame,
        text="Submit Information",
        command=handle_submit
    )
    submit_btn.grid(row=len(fields) + 1, column=0, columnspan=2, pady=20, sticky='s')

    root.mainloop()

# --- Application Execution ---

if __name__ == "__main__":
    create_database() # Ensure the database file and table are ready
    create_gui()      # Start the graphical interface