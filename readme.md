## 1. Penjelasan Program

### Aplikasi UDP

Aplikasi chat sederhana di mana server bertugas sebagai _relay_. Karena UDP bersifat _connectionless_, server mendengarkan port tertentu, dan setiap kali ada pesan masuk, server akan menyimpan alamat IP pengirim ke dalam `set` , kemudian broadcast pesan tersebut ke pengguna lain.

- **File:** `udp_server.py`, `udp_client.py`

### Aplikasi TCP (TCP Real-time Multi-thread Chat)

Aplikasi chat interaktif yang bersifat _connection-oriented_. Server menggunakan library `threading` bawaan Python untuk menangani banyak koneksi client secara bersamaan.

- **File:** `tcp_server.py`, `tcp_client.py`

---

## 2. Fitur

### Fitur UDP:

- **Multiple Clients:** Menggunakan struktur `set` untuk mengingat alamat _peers_ dan mem-broadcast pesan.
- **Message Logging:** Pesan yang diterima oleh server secara otomatis disimpan ke dalam file `udp_chat.log` menggunakan modul `logging` Python.
- **Validasi Input:** Client dilarang mengisi _username_ kosong atau yang mengandung karakter titik dua (`:`).

### Fitur TCP:

- **Multi-connection (Threading):** Server membuat _Thread_ mandiri untuk setiap client TCP yang terkoneksi, mencegah _blocking_.
- **Real-time Chat:** Pengguna bisa mengirim dan menerima pesan secara instan.
- **Command-based System:**
  - Ketik `/list` di sisi client untuk melihat daftar pengguna yang sedang online.
- **Error Handling:** Penanganan _disconnect_ yang halus saat client keluar paksa atau error jaringan, sehingga server tidak _crash_.

---

## 3. Cara Menjalankan Program

### Syarat

- Install Python versi 3.6 ke atas.

### Menjalankan Program UDP

1. Buka terminal/command prompt.
2. jalankan servernya dulu dengan command "python udp_server.py"
3. Lalu jalankan clientnya dengan command "python udp_client.py"

### Menjalankan Program TCP

1. Buka terminal/command prompt.
2. jalankan servernya dulu dengan command "python tcp_server.py"
3. Lalu jalankan clientnya dengan command "python tcp_client.py"
