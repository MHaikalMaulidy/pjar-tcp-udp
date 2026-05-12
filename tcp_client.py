import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 6001

def receive_messages(sock):
    """Menerima pesan dari TCP Server di background"""
    while True:
        try:
            data = sock.recv(1024).decode('utf-8')
            if not data: 
                print("\n[!] Terputus dari server.")
                break
            print(f"\r{data}\n> ", end="")
        except Exception:
            print("\n[!] Koneksi terputus/error.")
            break

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"[*] Menghubungkan ke server {HOST}:{PORT}...")
        client_socket.connect((HOST, PORT))
    except Exception as e:
        print(f"[!] Gagal terhubung ke server: {e}")
        sys.exit()

    print("=== TCP Real-time Chat ===")
    while True:
        username = input("Masukkan username Anda: ").strip()
        if username:
            break
            
    # Mengirim username ke server sebagai data pertama
    client_socket.send(username.encode('utf-8'))

    recv_thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
    recv_thread.start()

    while True:
        try:
            msg = input("> ")
            if msg.lower() == 'exit':
                break
            if msg.strip():
                client_socket.send(msg.encode('utf-8'))
        except KeyboardInterrupt:
            break

    client_socket.close()
    print("\n[*] Keluar dari aplikasi.")

if __name__ == "__main__":
    start_client()