import socket
import threading
import sys

# Konfigurasi Host dan Port 
HOST = '127.0.0.1'
PORT = 5001

def receive_messages(sock):
    """Fungsi berjalan di thread terpisah untuk menerima pesan dari server"""
    while True:
        try:
            data, _ = sock.recvfrom(1024)
            # Membersihkan baris saat ini dan mencetak pesan baru
            print(f"\r{data.decode('utf-8')}\n> ", end="")
        except:
            break

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    print("=== UDP Chat Client ===")
    # Validasi Input Sederhana
    while True:
        username = input("Masukkan username: ").strip()
        if username == "":
            print("[!] Username tidak boleh kosong.")
        elif ":" in username:
            print("[!] Username tidak boleh mengandung karakter titik dua (:).")
        else:
            break

    # Menjalankan thread untuk menerima pesan
    recv_thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
    recv_thread.start()

    print(f"[*] Selamat datang {username}! Ketik 'exit' untuk keluar.")
    
    # Mengirim pesan inisialisasi agar server mengetahui alamat IP & Port client ini
    join_msg = f"[SERVER] {username} telah bergabung ke chat."
    client_socket.sendto(join_msg.encode('utf-8'), (HOST, PORT))

    while True:
        try:
            msg = input("> ")
            if msg.lower() == 'exit':
                leave_msg = f"[SERVER] {username} keluar dari chat."
                client_socket.sendto(leave_msg.encode('utf-8'), (HOST, PORT))
                break
            
            # Format pesan: username: pesan
            if msg.strip():
                formatted_msg = f"{username}: {msg}"
                client_socket.sendto(formatted_msg.encode('utf-8'), (HOST, PORT))
        except KeyboardInterrupt:
            break

    client_socket.close()
    print("[*] Anda telah keluar dari chat.")

if __name__ == "__main__":
    start_client()