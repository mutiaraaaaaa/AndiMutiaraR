import os
import tkinter as tk
from tkinter import filedialog, messagebox
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Hash import SHA256

def generate_key(password: str) -> bytes:
    hasher = SHA256.new(password.encode('utf-8'))
    return hasher.digest()

def encrypt_file(input_filename: str, output_filename: str, password: str):
    key = generate_key(password)
    with open(input_filename, 'rb') as f:
        plaintext = f.read()
    
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))
    
    with open(output_filename, 'wb') as f:
        f.write(cipher.iv)
        f.write(ciphertext)

def decrypt_file(input_filename: str, output_filename: str, password: str):
    key = generate_key(password)
    with open(input_filename, 'rb') as f:
        iv = f.read(16)
        ciphertext = f.read()
        
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_data = unpad(cipher.decrypt(ciphertext), AES.block_size)
    
    with open(output_filename, 'wb') as f:
        f.write(decrypted_data)

# ============================================================
# 2. LOGIKA PEMBUATAN JENDELA APLIKASI (GUI TKINTER)
# ============================================================
class AplikasiEnkripsi:
    def __init__(self, jendela_utama):
        self.root = jendela_utama
        self.root.title("Aplikasi Enkripsi AES-256")
        self.root.geometry("480x250")
        self.root.resizable(False, False)

        # Variabel untuk menampung ketikan/pilihan user
        self.path_file = tk.StringVar()
        self.password_user = tk.StringVar()

        # --- Komponen 1: Pilih File ---
        tk.Label(self.root, text="Pilih File TXT:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(15, 2))
        kontainer_file = tk.Frame(self.root)
        kontainer_file.pack(fill="x", padx=20)
        
        tk.Entry(kontainer_file, textvariable=self.path_file, state="readonly", width=42).pack(side="left", padx=(0, 5))
        tk.Button(kontainer_file, text="Cari File...", command=self.pilih_file).pack(side="left")

        # --- Komponen 2: Input Password ---
        tk.Label(self.root, text="Masukkan Password:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(15, 2))
        tk.Entry(self.root, textvariable=self.password_user, show="*", width=54).pack(anchor="w", padx=20)

        # --- Komponen 3: Tombol Eksekusi ---
        kontainer_tombol = tk.Frame(self.root)
        kontainer_tombol.pack(pady=25)
        
        tk.Button(kontainer_tombol, text="🔒 ENKRIPSI", bg="#d9534f", fg="white", font=("Arial", 10, "bold"), width=12, height=2, command=self.aksi_enkripsi).pack(side="left", padx=15)
        tk.Button(kontainer_tombol, text="🔓 DEKRIPSI", bg="#5cb85c", fg="white", font=("Arial", 10, "bold"), width=12, height=2, command=self.aksi_dekripsi).pack(side="left", padx=15)

    def pilih_file(self):
        # Membuka jendela penjelajah file komputer
        file_terpilih = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("Encrypted Files", "*.enc")])
        if file_terpilih:
            self.path_file.set(file_terpilih)

    def aksi_enkripsi(self):
        file = self.path_file.get()
        pwd = self.password_user.get()

        if not file or not pwd:
            messagebox.showwarning("Peringatan", "File dan Password tidak boleh kosong!")
            return

        if not file.endswith('.txt'):
            messagebox.showerror("Error", "Pilih file berformat .txt untuk dienkripsi!")
            return

        try:
            file_output = file.replace(".txt", ".enc")
            encrypt_file(file, file_output, pwd)
            messagebox.showinfo("Sukses", f"File berhasil dienkripsi!\nHasil: {os.path.basename(file_output)}")
            self.password_user.set("") # Kosongkan kolom password setelah selesai
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengenkripsi: {str(e)}")

    def aksi_dekripsi(self):
        file = self.path_file.get()
        pwd = self.password_user.get()

        if not file or not pwd:
            messagebox.showwarning("Peringatan", "File dan Password tidak boleh kosong!")
            return

        if not file.endswith('.enc'):
            messagebox.showerror("Error", "Pilih file berformat .enc untuk didekripsi!")
            return

        try:
            file_output = file.replace(".enc", "_terpulih.txt")
            decrypt_file(file, file_output, pwd)
            messagebox.showinfo("Sukses", f"File berhasil didekripsi!\nHasil: {os.path.basename(file_output)}")
            self.password_user.set("") # Kosongkan kolom password setelah selesai
        except Exception as e:
            messagebox.showerror("Error", "Gagal mendekripsi! Password salah atau file rusak.")

# ============================================================
# 3. MENYALAKAN JENDELA UTAMA APLIKASI
# ============================================================
if __name__ == "__main__":
    app_jendela = tk.Tk()
    AplikasiEnkripsi(app_jendela)
    app_jendela.mainloop() # <--- Ini yang menahan agar jendela tidak langsung menutup