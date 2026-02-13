import re
from collections import defaultdict

# Nome del file da analizzare
FILE_NAME = "pacchetti.txt"

def analizza_pacchetti(file_path):
    """
    Analizza un file di dump del traffico di rete per estrarre statistiche su
    richieste HTTP, tempi di esecuzione e traffico dati.
    """
    print(f"--- Avvio Analisi del file: {file_path} ---")

    # Strutture dati per l'aggregazione
    statistiche_risorse = defaultdict(lambda: {'conteggio': 0, 'tempi_simulati': [], 'bytes_in_risposta': 0})
    statistiche_generali = {
        'totale_richieste': 0,
        'totale_risposte_200': 0,
        'bytes_totali_trasferiti': 0, # Content-Length + header
        'interfacce_osservate': set(),
        'protocolli_livello_4': set(),
        'flag_tcp_osservate': set(),
    }

    # Pattern Regex
    # Pattern per estrarre la richiesta HTTP (GET/POST) e l'URL
    pattern_richiesta = re.compile(r'Flags \[\.P\.\],.*length \d+: HTTP: (\w+) (/[\w\.\?=\&]+) HTTP/1.1')
    
    # Pattern per estrarre le informazioni della risposta HTTP
    pattern_risposta = re.compile(r'HTTP: HTTP/1.1 (\d{3} [\w ]+)')

    # Pattern per estrarre la Content-Length
    pattern_content_length = re.compile(r'Content-Length: (\d+)')

    # Pattern per estrarre il tempo di esecuzione simulato (per gli script PHP)
    pattern_tempo_simulato = re.compile(r'<p>Risposta del server con un tempo di esecuzione simulato: (\d+) ms</p>')

    # Pattern per estrarre l'interfaccia e le flag TCP
    pattern_metadata = re.compile(r'^(\d{2}:\d{2}:\d{2}\.\d+) (\w+) (In|Out) IP .*Flags (\[.+?\])')
    
    ultima_risorsa_analizzata = None
    content_length_corrente = 0
    
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for riga in f:
                riga = riga.strip()
                
                # 1. Estrazione metadati (Interfaccia e Flags TCP)
                match_metadata = pattern_metadata.search(riga)
                if match_metadata:
                    interfaccia = match_metadata.group(2)
                    flag_tcp = match_metadata.group(4).replace('.', '')
                    statistiche_generali['interfacce_osservate'].add(interfaccia)
                    statistiche_generali['flag_tcp_osservate'].add(flag_tcp)
                    
                    # Estrazione protocollo L4 (es. TCP)
                    if 'IP' in riga:
                        statistiche_generali['protocolli_livello_4'].add('TCP') # Basato sul contesto [Flags ...]

                # 2. Estrazione Richieste
                match_richiesta = pattern_richiesta.search(riga)
                if match_richiesta:
                    metodo, url = match_richiesta.groups()
                    statistiche_generali['totale_richieste'] += 1
                    # Memorizza l'URL per poterla associare alle successive info di risposta
                    ultima_risorsa_analizzata = url

                # 3. Estrazione Content-Length e Status Code
                match_content_length = pattern_content_length.search(riga)
                if match_content_length:
                    content_length_corrente = int(match_content_length.group(1))
                    statistiche_generali['bytes_totali_trasferiti'] += content_length_corrente
                
                match_risposta = pattern_risposta.search(riga)
                if match_risposta:
                    status_code_text = match_risposta.group(1)
                    if status_code_text.startswith('200'):
                        statistiche_generali['totale_risposte_200'] += 1

                # 4. Estrazione Tempo di Esecuzione Simulato (presente nel corpo delle risposte)
                match_tempo = pattern_tempo_simulato.search(riga)
                if match_tempo:
                    tempo_ms = int(match_tempo.group(1))
                    
                    if ultima_risorsa_analizzata:
                        statistiche_risorse[ultima_risorsa_analizzata]['conteggio'] += 1
                        statistiche_risorse[ultima_risorsa_analizzata]['tempi_simulati'].append(tempo_ms)
                        # Associa la Content-Length all'ultima risorsa vista (per i dinamici)
                        statistiche_risorse[ultima_risorsa_analizzata]['bytes_in_risposta'] = content_length_corrente


    except FileNotFoundError:
        print(f"Errore: Il file '{file_path}' non è stato trovato.")
        return

    # --- Elaborazione e Stampa dei Risultati ---
    
    print("\n=======================================================")
    print("        STATISTICHE GENERALI SUL TRAFFICO")
    print("=======================================================")
    print(f"** Totale Richieste HTTP: ** {statistiche_generali['totale_richieste']}")
    print(f"** Risposte '200 OK' (Successo): ** {statistiche_generali['totale_risposte_200']}")
    
    # Stima del traffico totale (solo Content-Length, senza header/TCP/IP)
    bytes_totali = statistiche_generali['bytes_totali_trasferiti']
    print(f"** Byte di Dati (Content-Length) Totali: ** {bytes_totali} bytes ({bytes_totali / 1024:.2f} KB)")
    
    print(f"** Interfacce di Rete Osservate: ** {', '.join(statistiche_generali['interfacce_osservate'])}")
    print(f"** Protocolli L4 Rilevati: ** {', '.join(statistiche_generali['protocolli_livello_4'])}")
    print(f"** Flag TCP Rilevate (Principali): ** {', '.join(sorted(statistiche_generali['flag_tcp_osservate']))} (SYN, ACK, PUSH, FIN, ecc.)")


    print("\n=======================================================")
    print("      ANALISI PER RISORSA/ENDPOINT (GET)")
    print("=======================================================")
    
    tempi_globali = []
    
    for risorsa, dati in statistiche_risorse.items():
        conteggio = dati['conteggio']
        tempi = dati['tempi_simulati']
        bytes_risposta = dati['bytes_in_risposta']
        
        # Statistiche sul tempo di esecuzione simulato
        if tempi:
            min_t = min(tempi)
            max_t = max(tempi)
            avg_t = sum(tempi) / len(tempi)
            tempi_globali.extend(tempi)
            
            # Formattazione per risorse dinamiche
            tempo_str = f"Min: {min_t}ms | Max: {max_t}ms | Avg: {avg_t:.2f}ms"
        else:
            # Formattazione per risorse statiche (solo Content-Length)
            tempo_str = "Statico / Tempo non simulato"

        print(f"\n[ENDPOINT] {risorsa}")
        print(f"  > Richieste Totali: {conteggio}")
        print(f"  > Dimensione Risposta (Content-Length): {bytes_risposta} bytes")
        print(f"  > Tempo di Esecuzione Simulato: {tempo_str}")
        

    print("\n=======================================================")
    print("       STATISTICHE PRESTAZIONALI (DINAMICHE)")
    print("=======================================================")
    if tempi_globali:
        print(f"Tempo di Esecuzione (Globale - Simulato):")
        print(f"  - Tempo Minimo Rilevato: {min(tempi_globali)} ms")
        print(f"  - Tempo Massimo Rilevato: {max(tempi_globali)} ms")
        print(f"  - Tempo Medio Rilevato: {sum(tempi_globali) / len(tempi_globali):.2f} ms")
    else:
        print("Nessun tempo di esecuzione simulato rilevato (Solo contenuto statico).")
    
    print("\n--- Analisi Completata ---")


if __name__ == "__main__":
    analizza_pacchetti(FILE_NAME)