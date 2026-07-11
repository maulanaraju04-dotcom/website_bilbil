import socket
import http.server
import socketserver
import os
import sys

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't need to be reachable, just used to find outgoing interface IP
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def run_server():
    # Change working directory to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    PORT = 8000
    local_ip = get_local_ip()
    
    # Define a clean request handler that doesn't print spammy logs unless requested
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            # Custom formatting for cleaner terminal output
            print(f"   [Akses] {self.address_string()} -> {args[0]}")

    print("=" * 60)
    print("        SMART FISHERMAN LOCAL WEB SERVER RUNNING")
    print("=" * 60)
    print("\nWeb server berhasil dijalankan!")
    print("\nUntuk mengakses website ini dari HP atau Laptop lain:")
    print("1. Pastikan HP/Laptop tersebut terhubung ke Wi-Fi / Jaringan yang sama.")
    print("2. Buka browser di HP/Laptop lain, lalu ketik alamat berikut:")
    print(f"\n   >>>   http://{local_ip}:{PORT}  <<<\n")
    print("-" * 60)
    print(f"Alamat akses dari komputer ini sendiri: http://localhost:{PORT}")
    print("Tekan Ctrl + C di jendela ini untuk mematikan server.")
    print("-" * 60)
    print("Log Aktivitas Akses:")

    try:
        # Allow reuse of local addresses
        socketserver.TCPServer.allow_reuse_address = True
        with socketserver.TCPServer(("0.0.0.0", PORT), QuietHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer dihentikan. Sampai jumpa!")
        sys.exit(0)
    except Exception as e:
        print(f"\nTerjadi kesalahan saat menjalankan server: {e}")
        input("\nTekan Enter untuk keluar...")

if __name__ == "__main__":
    run_server()
