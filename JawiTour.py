from tkinter import *
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tempat_wisata_linkedlist import tempat_wisata, Node, LinkedList
from tkinter import Scrollbar
import json

root = Tk()
root.title("Login")
root.geometry("1280x800")
root.configure(bg="#E9E2CE")
root.resizable(True, True)

def create_account():
    username_input = user.get()
    password_input = code.get()
    
    # Menyimpan data pengguna (username dan password) ke dalam file
    with open("acount_user.txt", "a") as file:
        file.write(f"{username_input},{password_input}\n")
    
    messagebox.showinfo("Info", "Akun berhasil dibuat!")

def update_average_rating(nama_tempat, label):
    rata_rata_rating = hitung_rata_rating(nama_tempat)
    label.config(text=f"Rating: {rata_rata_rating:.2f}")


def simpan_feedback(nama_tempat, rating, feedback):
    try:
        with open('feedback_rating.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    data.append({
        "nama_tempat": nama_tempat,
        "rating": rating,
        "feedback": feedback
    })

    with open('feedback_rating.json', 'w') as f:
        json.dump(data, f, indent=4)


def tampilkan_feedback(frame, nama_tempat):
    try:
        with open('feedback_rating.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    filtered_feedback = [fb for fb in data if fb['nama_tempat'] == nama_tempat]

    for widget in frame.winfo_children():
        widget.destroy()

    for fb in filtered_feedback:
        rating_label = tk.Label(frame, text=f"Rating: {'★' * fb['rating']}", font=("Arial", 12), anchor="w", justify="left")
        rating_label.pack(fill="x", pady=(5, 0))
        feedback_label = tk.Label(frame, text=f"Feedback: {fb['feedback']}", font=("Arial", 12), anchor="w", justify="left")
        feedback_label.pack(fill="x", pady=(0, 10))

    frame.update_idletasks()
    frame.update()

    

def hitung_rata_rating(nama_tempat):
    try:
        with open('feedback_rating.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        return 0

    ratings = [fb['rating'] for fb in data if fb['nama_tempat'] == nama_tempat]
    if ratings:
        return sum(ratings) / len(ratings)
    else:
        return 0



def tampilkan_informasi_tempat(index):
    tempat = filtered_places[index] if 'filtered_places' in globals() else tempat_wisata.dapatkan_semua_data()[index]


    # Pisahkan setiap bagian teks
    nama_text = f"{tempat['nama']}"
    deskripsi_text = f"{tempat['deskripsi']}"
    kategori_text = f"Kategori: {tempat['kategori']}"
    daerah_text = f"Daerah: {tempat['daerah']}"
    alamat_text = f"Alamat: {tempat['alamat']}"
    kontak_text = f"Kontak: {tempat['kontak']}"
    jam_text = f"Jam Buka - Jam Tutup: {tempat['jam buka-jam tutup']}"
    foto_path = tempat['gambar']  # Asumsikan ada kunci 'gambar' di dictionary

    # Buat layar baru untuk menampilkan informasi lengkap
    info_window = tk.Toplevel()
    info_window.title("Informasi Lengkap")
    info_window.geometry("1280x800")
    info_window.config(bg="#F4E7CE")

    # Tampilkan gambar
    image = Image.open(foto_path)
    image = image.resize((300, 300), Image.NEAREST)  # Sesuaikan ukuran gambar
    photo = ImageTk.PhotoImage(image)

    foto_label = tk.Label(info_window, image=photo)
    foto_label.image = photo  # Simpan referensi agar gambar tidak dihapus oleh garbage collector
    foto_label.place(x=20, y=20)  # Posisi gambar

    # Buat frame untuk informasi teks
    info_frame = tk.Frame(info_window, bg="#97BFB6", width=900, height=370)
    info_frame.place(x=350, y=20)

    def calculate_y_position(base_y, text_widget):
        text_widget.update_idletasks()  # Update ukuran widget
        bbox = text_widget.bbox("end-1c")  # Ambil bounding box dari teks terakhir
        if bbox:
            return base_y + bbox[1] + bbox[3] + 10  # Tambahkan posisi Y terakhir dengan tinggi teks dan margin
        else:
            return base_y
    # Buat frame untuk informasi teks
    info_frame = tk.Frame(info_window, bg="#97BFB6", width=900, height=400)
    info_frame.place(x=350, y=20)

    # Label untuk setiap bagian teks di dalam frame
    nama_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=nama_text, font=("Comic Sans MS", 24, "bold"))
    nama_label.place(x=20, y=0)

    deskripsi_label = tk.Label(info_frame, bg="#97BFB6", border=0, text="Deskripsi:", font=("Century", 12, "bold"))
    deskripsi_label.place(x=20, y=60)
    deskripsi_text_widget = tk.Text(info_frame, wrap=tk.WORD, font=("Century", 12), width=90, height=10, bg= "#97BFB6", border = 0)
    deskripsi_text_widget.insert(tk.END, deskripsi_text)
    deskripsi_text_widget.config(state=tk.DISABLED)
    deskripsi_text_widget.place(x=20, y=80)

    # Hitung posisi Y berdasarkan panjang deskripsi
    base_y = 80
    kategori_y = calculate_y_position(base_y, deskripsi_text_widget)

    kategori_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=kategori_text, font=("Century", 12))
    kategori_label.place(x=20, y=kategori_y)

    daerah_y = kategori_y + 20
    daerah_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=daerah_text, font=("Century", 12))
    daerah_label.place(x=20, y=daerah_y)

    alamat_y = daerah_y + 20
    alamat_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=alamat_text, font=("Century", 12))
    alamat_label.place(x=20, y=alamat_y)

    kontak_y = alamat_y + 20
    kontak_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=kontak_text, font=("Century", 12))
    kontak_label.place(x=20, y=kontak_y)

    jam_y = kontak_y + 20
    jam_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=jam_text, font=("Century", 12))
    jam_label.place(x=20, y=jam_y)


    
    rating_y = jam_y + 20
    rata_rata_rating = hitung_rata_rating(tempat['nama'])
    rata_rata_label = tk.Label(info_frame, bg="#97BFB6", border=0, text=f"Rating: {rata_rata_rating:.2f}", font=("Century", 12))
    rata_rata_label.place(x=20, y=rating_y)

    # Tambahkan frame untuk feedback
    feedback_frame = tk.Frame(info_window, bg="#F4E7CE")
    feedback_frame.place(x=350, y=450, width=900, height=300)

    rating_label = tk.Label(feedback_frame, text="Beri Rating (1-5):", font=("Arial", 12))
    rating_label.pack(anchor="w")
    
    rating_var = tk.IntVar()
    rating_var.set(0)

    rating_frame = tk.Frame(feedback_frame, bg="#F4E7CE")
    rating_frame.pack(anchor="w", pady=5)
   
    
    

    stars = []
    def update_stars(val):
        for i, star in enumerate(stars):
            if i < val:
                star.config(text="★")
            else:
                star.config(text="☆")
        rating_var.set(val)

    for i in range(1, 6):
        star = tk.Label(rating_frame, text="☆", font=("Arial", 24), cursor="hand2")
        star.pack(side="left", padx=5)
        star.bind("<Button-1>", lambda e, val=i: update_stars(val))
        stars.append(star)

    feedback_label = tk.Label(feedback_frame, text="Feedback:", font=("Arial", 12))
    feedback_label.pack(anchor="w")
    feedback_text = tk.Text(feedback_frame, wrap=tk.WORD, font=("Arial", 12), width=100, height=5)
    feedback_text.pack(anchor="w")

    def simpan_dan_tampilkan_feedback():
        rating = rating_var.get()
        feedback = feedback_text.get("1.0", tk.END).strip()
        if rating > 0 and feedback:
            simpan_feedback(tempat['nama'], rating, feedback)
            # Perbarui rata-rata rating
            update_average_rating(tempat['nama'], rata_rata_label)
            # Perbarui teks label rata-rata rating
            rata_rata_rating = hitung_rata_rating(tempat['nama'])
            rata_rata_label.config(text=f"Rating: {rata_rata_rating:.2f}")
            tampilkan_feedback(feedback_inner_frame, tempat['nama'])
            feedback_text.delete("1.0", tk.END)
            update_stars(0)  # Reset bintang


    



    simpan_button = tk.Button(feedback_frame, text="Simpan", command=simpan_dan_tampilkan_feedback)
    simpan_button.pack(anchor="w", pady=10)

    # Frame untuk menampilkan feedback yang sudah disimpan
    feedback_list_frame = tk.Frame(info_window, bg="#F4E7CE")
    feedback_list_frame.place(x=20, y=350, width=300, height=400)


    feedback_scrollbar = tk.Scrollbar(feedback_list_frame)
    feedback_scrollbar.pack(side="right", fill="y")

    feedback_canvas = tk.Canvas(feedback_list_frame, bg="#F4E7CE", yscrollcommand=feedback_scrollbar.set)
    feedback_canvas.pack(side="left", fill="both", expand=True)

    feedback_scrollbar.config(command=feedback_canvas.yview)

    feedback_inner_frame = tk.Frame(feedback_canvas, bg="#F4E7CE")
    feedback_canvas.create_window((0, 0), window=feedback_inner_frame, anchor="nw")

    feedback_inner_frame.bind("<Configure>", lambda e: feedback_canvas.configure(scrollregion=feedback_canvas.bbox("all")))

    tampilkan_feedback(feedback_inner_frame, tempat['nama'])
    
    info_window.mainloop()
    


def buka_menu_utama(username):
    layar =tk.Tk()
    layar.title("Menu Utama")
    layar.geometry("1280x800")
    layar.config(bg="#F4E7CE")

    image = Image.open(r"C:\Users\User\Downloads\MainMenuu .png") 
    photo = ImageTk.PhotoImage(image)
    # Tampilkan gambar menggunakan Label
    label_gambar = Label(layar, image=photo)
    label_gambar.image = photo  # Untuk menghindari garbage collection
    label_gambar.place(x=0, y=0)

    heading = Label(layar, text="Where to?", fg="black", bg="#F4E7CE", font=("Adigiana Toybox", 35, 'bold'))
    heading.place(x=530, y=25)

    def on_focus_in(event):
        search_entry.delete(0, "end")  # Menghapus teks default saat kotak masukan mendapatkan fokus

    def on_focus_out(event):
        name = search_entry.get()
        if name == "Place to go....":
            search_entry.delete(0, "end")
            search_entry.insert(0, "Place to go....")

    search_entry = tk.Entry(layar, border=0, font=("Microsoft YaHei UI Light", 12), width=70)
    search_entry.place(x=340, y=106)
    search_entry.insert(0, "Place to go....")
    search_entry.bind("<FocusIn>", on_focus_in)
    search_entry.bind("<FocusOut>", on_focus_out)

    search_button = tk.Button(layar, text="Cari", border=0, command=lambda: cari_tempat_per_huruf(search_entry.get()), bg="#97BFB6", fg="black")
    search_button.place(x=1020, y=108)

    def tambahkan_item(gambar_path, nama_tempat, daerah, kategori, index):
        img = Image.open(gambar_path)
        img = img.resize((225, 225), Image.NEAREST)
        img = ImageTk.PhotoImage(img)

        rata_rata_rating = hitung_rata_rating(nama_tempat)
        

        label_nama = tk.Label(canvas, text=nama_tempat, font=("Tw Cen MT Condensed Extra Bold", 12), compound=tk.TOP, image=img)
        label_nama.image = img
        label_nama.place(x=50, y=index * 225 + 50)

        label_daerah = tk.Label(canvas, text=f"⚲ {daerah} ✧ {kategori} ✧ Rating: {rata_rata_rating:.2f}", font=("Centaur", 10))
        label_daerah.place(x=50, y=index * 225 + 200)

        button_detail = tk.Button(canvas, text="Tampilkan", border=0, bg="white", command=lambda index=index: tampilkan_informasi_tempat(index))
        button_detail.place(x=50, y=index * 225 + 225)

        row = index // columns
        col = index % columns

        x_spacing = 40
        y_spacing = 150

        canvas.create_window(col * (225 + x_spacing), row * (225 + y_spacing), anchor=tk.NW, window=label_nama)
        canvas.create_window(col * (225 + x_spacing), row * (225 + y_spacing) + 250, anchor=tk.NW, window=label_daerah)
        canvas.create_window(col * (225 + x_spacing) + 90, row * (225 + y_spacing) + 280, anchor=tk.NW, window=button_detail)   

        canvas.config(scrollregion=(0, 0, columns * (800 + x_spacing), (rows + 1) * (800 + y_spacing)))

    canvas = tk.Canvas(layar, width=1150, height=750)
    canvas.place(x=215, y=150)

    scrollbar = ttk.Scrollbar(layar, orient=tk.VERTICAL, command=canvas.yview)
    scrollbar.place(x=1250, y=150, height=700)
    canvas.configure(yscrollcommand=scrollbar.set)

    rows = 11
    columns = 4

    # Tambahkan item (gambar dan teks) ke dalam canvas dari list
    for i, tempat in enumerate(tempat_wisata.dapatkan_semua_data()):
        nama_tempat = tempat["nama"]
        gambar_tempat = tempat["gambar"]
        daerah_tempat = tempat["daerah"]
        kategori_tempat = tempat["kategori"]
        tambahkan_item(gambar_tempat, nama_tempat, daerah_tempat, kategori_tempat, i)


    

    # Buat Canvas untuk filter
    filter_canvas = tk.Canvas(layar, width=200, height=750)
    filter_canvas.place(x=0, y=150)

    # Buat Scrollbar untuk filter_canvas
    filter_scrollbar = ttk.Scrollbar(layar, orient=tk.VERTICAL, command=filter_canvas.yview)
    filter_scrollbar.place(x=200, y=150, height=750)
    filter_canvas.configure(yscrollcommand=filter_scrollbar.set)

    # Frame untuk meletakkan filter
    filter_frame = tk.Frame(filter_canvas)
    filter_canvas.create_window((0, 0), window=filter_frame, anchor="nw")

    daerah_list = sorted(set(tempat["daerah"] for tempat in tempat_wisata.dapatkan_semua_data()))
    kategori_list = sorted(set(tempat["kategori"] for tempat in tempat_wisata.dapatkan_semua_data()))

    daerah_vars = []
    kategori_vars = []

    def update_scrollregion():
        filter_canvas.update_idletasks()
        filter_canvas.config(scrollregion=(0, 0, 500, frame_height))


    def update_listbox():
        selected_daerah = [daerah for daerah, var in zip(daerah_list, daerah_vars) if var.get()]
        selected_kategori = [kategori for kategori, var in zip(kategori_list, kategori_vars) if var.get()]
        selected_ratings = [i for i, var in enumerate(rating_vars, 1) if var.get()]

        canvas.delete("all")

        filtered_data = [
            tempat for tempat in sorted(tempat_wisata.dapatkan_semua_data(), key=lambda x: x['nama'])
            if (not selected_daerah or tempat["daerah"] in selected_daerah) and
            (not selected_kategori or tempat["kategori"] in selected_kategori)
        ]
        # Simpan data yang sudah difilter untuk penggunaan selanjutnya
        global filtered_places
        filtered_places = filtered_data
        
        if selected_ratings:
            filtered_data = [
                tempat for tempat in filtered_data
                if int(round(hitung_rata_rating(tempat['nama']))) in selected_ratings
            ]
        
        for i, tempat in enumerate(filtered_data):
            nama_tempat = tempat["nama"]
            gambar_tempat = tempat["gambar"]
            daerah_tempat = tempat["daerah"]
            kategori_tempat = tempat["kategori"]
            tambahkan_item(gambar_tempat, nama_tempat, daerah_tempat, kategori_tempat, i)

        update_scrollregion()



    # Tambahkan judul untuk rating
    rating_label = tk.Label(filter_frame, border=0, bg="#97BFB6", text="Rating", font=("Arial", 12, "bold"))
    rating_label.pack(anchor="w", pady=(0, 10))
    
    rating_vars = []
    for i in range(1, 6):
        var = tk.BooleanVar()
        rating_vars.append(var)
        stars = "★" * i  # Menggunakan simbol bintang sebanyak i
        cb = tk.Checkbutton(filter_frame, text=stars, variable=var, command=update_listbox)
        cb.pack(anchor="w")

    # Tambahkan judul untuk daerah
    daerah_label = tk.Label(filter_frame, border=0, bg= "#97BFB6", text="Daerah", font=("Arial", 12, "bold"))
    daerah_label.pack(anchor="w", pady=(10, 10))
    # Menambahkan checkbox untuk setiap daerah dan kategori
    for daerah in daerah_list:
        var = tk.BooleanVar()
        daerah_vars.append(var)
        cb = tk.Checkbutton(filter_frame, text=daerah, variable=var, command=update_listbox)
        cb.pack(anchor="w")

    # Tambahkan judul untuk kategori
    kategori_label = tk.Label(filter_frame, border=0, bg= "#97BFB6", text="Kategori", font=("Arial", 12, "bold"))
    kategori_label.pack(anchor="w", pady=(20, 10))

    for kategori in kategori_list:
        var = tk.BooleanVar()
        kategori_vars.append(var)
        cb = tk.Checkbutton(filter_frame, text=kategori, variable=var, command=update_listbox)
        cb.pack(anchor="w")

    total_checkboxes = len(daerah_list) + len(kategori_list) + 10
    checkbox_height = 100
    frame_height = total_checkboxes * checkbox_height
    filter_frame.config(height=frame_height, width=300)

    filter_canvas.update_idletasks()
    filter_canvas.config(scrollregion=(0, 0, 300, frame_height))
    

    def merge_sort(arr):
        if len(arr) > 1:
            mid = len(arr) // 2
            left_half = arr[:mid]
            right_half = arr[mid:]

            merge_sort(left_half)
            merge_sort(right_half)

            i = j = k = 0

            while i < len(left_half) and j < len(right_half):
                if left_half[i]["nama"].lower() < right_half[j]["nama"].lower():
                    arr[k] = left_half[i]
                    i += 1
                else:
                    arr[k] = right_half[j]
                    j += 1
                k += 1

            while i < len(left_half):
                arr[k] = left_half[i]
                i += 1
                k += 1

            while j < len(right_half):
                arr[k] = right_half[j]
                j += 1
                k += 1

    def cari_tempat_per_huruf(huruf):
        tempat_data = tempat_wisata.dapatkan_semua_data()
        sorted_tempat_data = tempat_data.copy()  # Salin data untuk menjaga aslinya tidak terpengaruh
        merge_sort(sorted_tempat_data)  # Urutkan data menggunakan Merge Sort

        # Lakukan pencarian biner pada data yang sudah diurutkan
        low, high = 0, len(sorted_tempat_data) - 1
        found = False
        result = []

        while low <= high:
            mid = (low + high) // 2
            nama_tempat = sorted_tempat_data[mid]["nama"].lower()

            if nama_tempat.startswith(huruf.lower()):
                found = True
                result.append(sorted_tempat_data[mid])
                left = mid - 1
                right = mid + 1

                while left >= 0 and sorted_tempat_data[left]["nama"].lower().startswith(huruf.lower()):
                    result.append(sorted_tempat_data[left])
                    left -= 1

                while right < len(sorted_tempat_data) and sorted_tempat_data[right]["nama"].lower().startswith(huruf.lower()):
                    result.append(sorted_tempat_data[right])
                    right += 1
                break
            elif nama_tempat < huruf.lower():
                low = mid + 1
            else:
                high = mid - 1

        if found:
            canvas.delete("all")
            for i, tempat in enumerate(result):
                tambahkan_item(tempat["gambar"], tempat["nama"], tempat["daerah"], tempat["kategori"], i)
        else:
            messagebox.showinfo("Info", f"Tidak ada tempat wisata yang ditemukan!")




# Fungsi login dan menu utama
def login():
    username_input = user.get()
    password_input = code.get()

    # Membaca data pengguna dari file
    if not username_input or not password_input:
        messagebox.showerror("Error", "Username dan Password harus diisi.")
        return

    with open("acount_user.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            stored_username, stored_password = line.strip().split(',')
            if username_input == stored_username and password_input == stored_password:
                root.destroy()  # Tutup jendela login
                buka_menu_utama(username_input)  # Buka jendela menu utama
                return

    messagebox.showerror("Error", "Username atau password salah.")

img = PhotoImage(file=r"C:\Users\User\Downloads\Awall.png")
label_img = Label(root, image=img, bg="#E9E2CE").place(x=0,y=0)


frame = Frame(root, width=450, height=450, bg="#97BFB6")
frame.place(x=450, y=150)

heading = Label(frame, text="Sign in", fg="#57a1f8", bg="#97BFB6", font=("Microsoft YaHei UI Light", 28, 'bold'))
heading.place(x=180, y=10)

def on_enter_user(e):
    user.delete(0, "end")
    
def on_leave_user(e):
    name = user.get()
    if name == "Username":
        user.delete(0, "end")
        user.insert(0, "Username")

user = Entry(frame, width=25, fg="black", border=0, bg="#97BFB6", font=("Microsoft YaHei UI Light", 12))
user.place(x=60, y=93)
user.insert(0, "Username")
user.bind("<FocusIn>", on_enter_user)
user.bind("<FocusOut>", on_leave_user)

Frame(frame, width=350, height=2, bg="black").place(x=55, y=120)

def toggle_password_visibility():
    if show_password.get() == 0:
        code.config(show="*")
    else:
        code.config(show="")
def on_enter_code(e):
    code.delete(0, "end")
    code.config(show="*")  # Menampilkan karakter password sebagai "*"
    show_password.set(0)
def on_leave_code(e):
    name = code.get()
    if name == "Password":
        code.delete(0, "end")
        code.config(show="")  # Menampilkan karakter password sebagai teks biasa
        code.insert(0, "Password")
        show_password.set(1)
show_password = IntVar()
code = Entry(frame, width=25, fg="black", border=0, bg="#97BFB6", font=("Microsoft YaHei UI Light", 12))
code.place(x=60, y=160)
code.insert(0, "Password")
code.bind("<FocusIn>", on_enter_code)
code.bind("<FocusOut>", on_leave_code)
toggle_button = Checkbutton(frame, bg= "#97BFB6", variable=show_password, command=toggle_password_visibility)
toggle_button.place(x=380, y=168)
Frame(frame, width=350, height=2, bg="black").place(x=55, y=190)

def sign_in():
    login()

Button(frame, width=46, pady=7, text="Sign in", bg="#57a1f8", fg="white", border=0, command=sign_in).place(x=67, y=240)
label = Label(frame, text="Don't have an account?", fg="black", bg="#97BFB6", font=("Microsoft YaHei UI Light", 10))
label.place(x=120, y=320)

def on_enter_sign_up(e):
    sign_up.config(fg='blue')

def on_leave_sign_up(e):
    sign_up.config(fg='#57a1f8')

def open_sign_up():
    root = Toplevel()
    root.title("Sign Up")
    root.geometry('1280x800')
    root.configure(bg="#4767A5")
    root.resizable(False, False)

    image = PhotoImage(file=r"C:\Users\User\Downloads\Awall.png")
    label_image = Label(root, image=img).place(x=0,y=0)

    frame = Frame(root, width=400, height=400, bg="#97BFB6")
    frame.place(x=440, y=110)

    signup_label = Label(root, text="Sign Up", fg="#57a1f8", bg="#97BFB6", font=("Microsoft YaHei UI Light", 28, 'bold'))
    signup_label.place(x=560,y=130)

    def on_entry_click(event):
        name = username_entry.get()
        if name == "Username":
            username_entry.delete(0, "end")

    def on_focus_out(event):
        name = username_entry.get()
        if not name:
            username_entry.insert(0, "Username")


    username_entry = Entry(root, width=30, border=0, bg="#97BFB6", font=("Microsoft YaHei UI Light", 11), fg='black')
    username_entry.place(x=495, y=220)
    username_entry.insert(0, "Username")
    username_entry.bind("<FocusIn>", on_entry_click)
    username_entry.bind("<FocusOut>", on_focus_out)

    Frame(root, width=300, height=2, bg="black").place(x=490, y=245)

    def toggle_password_click():
        if show_code.get() == 0:
            password_entry.config(show="*")
        else:
            password_entry.config(show="")
    def on_enter_click(e):
        password_entry.delete(0, "end")
        password_entry.config(show="*")  # Menampilkan karakter password sebagai "*"
        show_code.set(0)
    def on_leave_click(e):
        name = password_entry.get()
        if not name:
            password_entry.config(show="")
            password_entry.insert(0, "Password")
            show_code.set(1)
    show_code = IntVar()
    password_entry = Entry(root, width=30,border=0, bg="#97BFB6", font=("Microsoft YaHei UI Light", 11))
    password_entry.place(x=495,y=285)
    password_entry.insert(0, "Password")
    password_entry.bind("<FocusIn>", on_enter_click)
    password_entry.bind("<FocusOut>", on_leave_click)
    toggle_click = Checkbutton(root, variable=show_code,  bg="#97BFB6", command=toggle_password_click)
    toggle_click.place(x=765, y=280)
    Frame(root, width=300, height=2, bg="black").place(x=490, y=310)

    def create_new_account():
        new_username = username_entry.get()
        new_password = password_entry.get()

        with open("acount_user.txt", "a") as file:
            file.write(f"{new_username},{new_password}\n")

        messagebox.showinfo("Info", "Akun baru berhasil dibuat!")

    signup_button = Button(root, text="Sign Up", width=40, bg="#57a1f8", fg="white", border=0, command=create_new_account)
    signup_button.place(x=500,y=380)

sign_up = Button(frame, width=6, text="Sign up", border=0, bg="#97BFB6", cursor="hand2", fg="#57a1f8", command=open_sign_up)
sign_up.place(x=270, y=322)
sign_up.bind("<Enter>", on_enter_sign_up)
sign_up.bind("<Leave>", on_leave_sign_up)

root.mainloop()















