import socket
import threading

HOST = '127.0.0.1'
PORT = 6001

# Menyimpan koneksi aktif dalam dictionary format {username: socket_object}
active_clients = {}

def broadcast(message, sender_socket=None):
    """Kirim pesan ke semua client yang terhubung, kecuali pengirim"""
    for user, client_sock in active_clients.items():
        if client_sock != sender_socket:
            try:
                client_sock.send(message.encode('utf-8'))
            except Exception as e:
                print(f"[!] Gagal mengirim pesan ke {user}: {e}")

def handle_client(client_socket, addr):
    """Menangani komunikasi individual dengan satu client (dijalankan via Thread)"""
    try:
        # Pesan pertama yang diterima akan dianggap sebagai username
        username = client_socket.recv(1024).decode('utf-8')
        active_clients[username] = client_socket
        
        print(f"[*] KONEKSI BARU: {username} terhubung dari {addr[0]}:{addr[1]}")
        broadcast(f"[SERVER] {username} bergabung ke dalam chat!")
        
        # Kirim sambutan selamat datang ke client baru
        client_socket.send(f"[SERVER] Selamat datang {username}! Gunakan /list untuk melihat user online.".encode('utf-8'))
        
    except Exception as e:
        print(f"[!] Error saat registrasi client {addr}: {e}")
        client_socket.close()
        return

    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            
            if message.startswith('/list'):
                users = ", ".join(active_clients.keys())
                response = f"[SERVER] User online: {users}"
                client_socket.send(response.encode('utf-8'))
            else:
                # FITUR: Chat Real-time
                print(f"[{username}] {message}")
                broadcast(f"{username}: {message}", client_socket)
                
        except Exception:
            break

    # Disconnect handling
    print(f"[*] DISKONEKSI: {username} telah terputus.")
    if username in active_clients:
        del active_clients[username]
    client_socket.close()
    broadcast(f"[SERVER] {username} telah meninggalkan chat.")

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"[*] TCP Server berjalan di {HOST}:{PORT} dan siap menerima koneksi...")
    except Exception as e:
        print(f"[!] Gagal memulai server: {e}")
        return

    while True:
        try:
            # Menerima koneksi baru
            conn, addr = server_socket.accept()
            # Membuat thread baru untuk menangani client tersebut
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.start()
            print(f"[*] Active Connections: {threading.active_count() - 1}")
        except KeyboardInterrupt:
            print("\n[*] Mematikan server...")
            break

    server_socket.close()

if __name__ == "__main__":
    start_server()