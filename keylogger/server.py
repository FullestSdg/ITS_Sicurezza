# server_con_salvataggio.py (DA ESEGUIRE SU WINDOWS)
import socket

# Ascolta su tutte le interfacce
HOST = '0.0.0.0'
PORT = 12345
OUTPUT_FILE = "log_ricevuti_dalla_vm.txt"

def start_server():
    print(f"[*] Server in ascolto su Windows (Porta {PORT})...")
    print(f"[*] I dati verranno salvati in: {OUTPUT_FILE}")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        
        while True:
            conn, addr = s.accept()
            with conn:
                # Ricezione dati
                data = conn.recv(4096)
                if data:
                    messaggio = data.decode('utf-8', errors='ignore')
                    print(f"[RICEVUTO da {addr[0]}]: {messaggio}")
                    
                    # SALVATAGGIO SU FILE
                    with open(OUTPUT_FILE, "a") as f:
                        f.write(messaggio)

if __name__ == "__main__":
    start_server()