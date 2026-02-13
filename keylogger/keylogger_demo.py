#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
LEZIONE 5: CONCETTO DI KEYLOGGER (SPYWARE)
Simulazione didattica del funzionamento di un Keylogger.

ATTENZIONE: Questo script NON cattura i tasti reali del sistema operativo 
(per motivi di sicurezza e portabilità). Simula invece la cattura di input 
in un ambiente controllato.
"""

import sys
import time
import datetime

def simulate_keylogging():
    print("====================================================")
    print("   LABORATORIO SICUREZZA: CONCETTO DI KEYLOGGER     ")
    print("====================================================")
    
    print("\nCos'è un Keylogger?")
    print("È un tipo di Spyware che registra ogni tasto premuto dall'utente.")
    print("Obiettivo: Rubare password, carte di credito e conversazioni private.")
    
    print("\n[SIMULAZIONE]: Immagina che questo script sia in esecuzione in background.")
    print("Tutto ciò che scrivi qui sotto verrà 'intercettato' e salvato in un file nascosto.")
    
    log_file = "hidden_log.txt"
    print(f"\n[INFO]: I dati verranno salvati in: {log_file}")
    
    print("\nDigita qualcosa (es. una password fittizia o una frase) e premi INVIO:")
    user_input = input("> ")
    
    # Registrazione del timestamp e del contenuto
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] Input intercettato: {user_input}\n"
    
    with open(log_file, "a") as f:
        f.write(log_entry)
        
    print("\n--- ANALISI POST-ATTACCO ---")
    time.sleep(1)
    print(f"L'attaccante ora apre il file '{log_file}' e legge:")
    print(f"  {log_entry.strip()}")
    
    print("\n[CONCLUSIONE]:")
    print("1. Il Keylogger opera silenziosamente.")
    print("2. I dati vengono spesso inviati via rete (Layer 7) a un server remoto (C2).")
    print("3. La prevenzione include l'uso di Antivirus, 2FA e tastiere virtuali.")

if __name__ == "__main__":
    simulate_keylogging()
