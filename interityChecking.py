import hashlib
import tkinter as tk
from tkinter import filedialog, ttk

# Core Functions
def generate_hash(file_path, algorithm='sha512'):
    """Generate a hash for the selected file using the chosen algorithm."""
    try:
        with open(file_path, 'rb') as file:
            hasher = hashlib.new(algorithm)
            while chunk := file.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()
    except FileNotFoundError:
        return "Error: File not found."
    except ValueError:
        return f"Error: Algorithm '{algorithm}' not supported."

def copy_to_clipboard():
    """Copy the hash value to the clipboard."""
    if "Hash" in result_var.get():
        hash_value = result_var.get().split("\n", 1)[1]
        root.clipboard_clear()
        root.clipboard_append(hash_value)
        root.update()
        result_var.set("Hash copied to clipboard!")
    else:
        result_var.set("No hash value to copy!")

def check_integrity():
    """Compare the original hash with the generated hash."""
    original_hash = original_hash_var.get()
    if "Hash" in result_var.get():
        generated_hash = result_var.get().split("\n", 1)[1]
        if original_hash and generated_hash:
            if original_hash == generated_hash:
                result_var.set("File Is Not Modified")
            else:
                result_var.set("File Is Modified")
        else:
            result_var.set("Error: Original or Generated Hash is missing.")
    else:
        result_var.set("Error: Generate the hash first.")

# GUI Logic
def browse_file():
    """Open a file dialog for selecting a file."""
    file_path_var.set(filedialog.askopenfilename())

def generate_hash_gui():
    """Generate hash and display it in the interface."""
    file_path, algorithm = file_path_var.get(), algo_var.get()
    if not file_path:
        result_var.set("Error: No file selected.")
    else:
        hash_value = generate_hash(file_path, algorithm)
        result_var.set(f"Hash ({algorithm}):\n{hash_value}")

# Tkinter GUI Setup
root = tk.Tk()
root.title("CyberVault Integrity Checker")
root.geometry("650x500")
root.configure(bg="#1C2833")

# Variables
file_path_var = tk.StringVar()
algo_var = tk.StringVar(value="sha512")
result_var = tk.StringVar()
original_hash_var = tk.StringVar()

# Styling
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", foreground="#ECF0F1", background="#1C2833", font=("Arial", 12))
style.configure("TButton", font=("Arial", 10, "bold"), padding=8)
style.configure("Check.TButton", font=("Arial", 10, "bold"), padding=8, background="#008080", foreground="white")
style.map("Check.TButton", background=[("active", "#006666")])

# Interface Layout
header = ttk.Label(root, text="CyberVault Hash Integrity Tool", style="TLabel", font=("Arial", 18, "bold"))
header.pack(pady=15)

# 1. File Selection
file_frame = ttk.Frame(root)
file_frame.pack(pady=5)
ttk.Label(file_frame, text="Select a File:", style="TLabel").grid(row=0, column=0, padx=5, pady=5)
ttk.Entry(file_frame, textvariable=file_path_var, width=40).grid(row=0, column=1, padx=5, pady=5)
ttk.Button(file_frame, text="Browse", command=browse_file).grid(row=0, column=2, padx=5, pady=5)

# 2. Algorithm Selection
algo_frame = ttk.Frame(root)
algo_frame.pack(pady=5)
ttk.Label(algo_frame, text="Select Algorithm:", style="TLabel").grid(row=0, column=0, padx=5, pady=5)
ttk.OptionMenu(algo_frame, algo_var, "md5", "sha512").grid(row=0, column=1, padx=5, pady=5)

# 3. Generate Hash Button
ttk.Button(root, text="Generate Hash", command=generate_hash_gui).pack(pady=10)

# 4. Show the Generated Hash Value
result_frame = ttk.Frame(root)
result_frame.pack(pady=5)
result_label = ttk.Label(result_frame, textvariable=result_var, wraplength=600, relief="groove", padding=10,
                         background="#FDFEFE", anchor="w", justify="left", font=("Arial", 12, "bold"),
                         foreground="darkblue")
result_label.pack(fill="x")

# 5. Copy to Clipboard Button
ttk.Button(root, text="Copy Hash to Clipboard", command=copy_to_clipboard).pack(pady=5)

# 6. Original Hash Value Section
original_hash_frame = ttk.Frame(root)
original_hash_frame.pack(pady=10)
ttk.Label(original_hash_frame, text="Original Hash Value:", style="TLabel").grid(row=0, column=0, padx=5, pady=5)
ttk.Entry(original_hash_frame, textvariable=original_hash_var, width=50).grid(row=0, column=1, padx=5, pady=5)

# 7. Check Integrity Button
ttk.Button(root, text="Check Integrity", command=check_integrity, style="Check.TButton").pack(pady=10)

# Run the GUI
root.mainloop()
