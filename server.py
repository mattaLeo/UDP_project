import socket
import random
import time

HOST = '127.0.0.1'
PORT = 12345
DROP_PROB = 0.3
BUFFER = 4096

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
print(f"[SERVER] in ascolto su {HOST}:{PORT} (drop prob {DROP_PROB*100:.0f}%)")

received_messages = set()  # per tracciare i messaggi già processati

try:
    while True:
        data, addr = sock.recvfrom(BUFFER)
        text = data.decode(errors='ignore')

        if text in received_messages:
            # Messaggio duplicato: non stampiamo ACK, ma possiamo loggare
            print(f"[DUPLICATO] Messaggio già ricevuto: {text!r} da {addr}")
            continue

        r = random.random()
        print(f"[DEBUG] random={r:.3f}")

        if r < DROP_PROB:
            print(f"[DROPPED] da {addr} messaggio: {text!r} (r={r:.3f})")
            continue

        # Ritardo casuale tra 0 e 5 secondi prima di rispondere
        delay = random.uniform(0, 5)
        print(f"[DELAY] ritardo ACK {delay:.2f}s per messaggio {text!r}")
        time.sleep(delay)

        # Prima volta che riceviamo questo messaggio: logghiamo e rispondiamo
        print(f"[RECEIVED] da {addr} messaggio: {text!r} (r={r:.3f})")
        reply = f"ACK: {text}"
        sock.sendto(reply.encode(), addr)

        received_messages.add(text)

except KeyboardInterrupt:
    print("\n[SERVER] terminato dall'utente")
finally:
    sock.close()
