import random
import string
import tkinter as tk
from tkinter import messagebox, filedialog

def generate_password(length):
    if length > 55:
        raise ValueError("Panjang password tidak boleh lebih dari 55 karakter")
    
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

def save_password_to_file(password):
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
    if file_path:
        with open(file_path, 'w') as file:
            file.write(password)
        messagebox.showinfo("Berhasil", f"Password telah disimpan dalam file '{file_path}'")

def create_password():
    try:
        length = int(length_entry.get())
        password = generate_password(length)
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        
        save_option = messagebox.askyesno("Simpan Password", "Apakah Anda ingin menyimpan password ini ke file?")
        if save_option:
            save_password_to_file(password)
    except ValueError as e:
        messagebox.showerror("Error", "Panjang password harus berupa angka dan tidak boleh lebih dari 55 karakter.")
    except Exception as e:
        messagebox.showerror("Terjadi Kesalahan", str(e))

# Setup GUI
root = tk.Tk()
root.title("Password Maker")

label_title = tk.Label(root, text="Password Maker", font=("Arial", 16))
label_title.pack(pady=10)
label_title = tk.Label(root, text="Yogi Ario", font=("Arial", 12))
label_title.pack(pady=10)

tk.Label(root, text="Panjang Password (maks 55 karakter):").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack(pady=5)

tk.Button(root, text="Buat Password", command=create_password).pack(pady=5)

tk.Label(root, text="Password:").pack(pady=5)
password_entry = tk.Entry(root, width=50)
password_entry.pack(pady=5)

root.mainloop()
