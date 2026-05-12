import socket
import logging

# Menyimpan log pesan kedalam file udp_chat.log
logging.basicConfig(
    filename='udp_chat.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(message)s'
)

# Konfigurasi Host dan Port
HOST = '127.0.0.1'
PORT = 5001

def start_server():
    # Membuat socket UDP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    try:
        server_socket.bind((HOST, PORT))
        print(f"[*] UDP Server berjalan di {HOST}:{PORT}")
    except Exception as e:
        print(f"[!] Gagal bind ke port: {e}")
        return

    # Set untuk menyimpan alamat client yang terhubung (IP, Port)
    clients = set()

    while True:
        try:
            # Menerima data dari client
            data, addr = server_socket.recvfrom(1024)
            message = data.decode('utf-8')
            
            # Menambahkan client ke daftar jika belum ada
            clients.add(addr)
            
            print(f"[{addr[0]}:{addr[1]}] {message}")
            logging.info(f"[{addr[0]}:{addr[1]}] {message}")

            # Broadcast pesan ke semua client lain
            for client in clients:
                if client != addr:
                    server_socket.sendto(data, client)
                    
        except KeyboardInterrupt:
            print("\n[*] Server dihentikan oleh user.")
            break
        except Exception as e:
            print(f"[!] Terjadi error: {e}")

    server_socket.close()

if __name__ == "__main__":
    start_server()