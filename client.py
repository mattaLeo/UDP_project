import socket
import time

SERVER = ('127.0.0.1', 12345)
TIMEOUT = 2.5
RETRY_INTERVAL = 2.5
NUM_MESSAGES = 10

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(TIMEOUT)

ack_received = 0
sent_messages = set()
acked_messages = set()

for i in range(1, NUM_MESSAGES + 1):
    message = f"Messaggio numero {i}"
    attempts = 0
    acked = False

    while not acked:
        attempts += 1

        if message not in sent_messages:
            print(f"[CLIENT] Inviato: {message}")
            sent_messages.add(message)
        else:
            print(f"[CLIENT] Ritrasmissione tentativo {attempts} per: {message}")

        try:
            sock.sendto(message.encode(), SERVER)
            data, addr = sock.recvfrom(4096)
            ack = data.decode()

            if ack not in acked_messages:
                print(f"[CLIENT] Ricevuto ACK: {ack}")
                acked_messages.add(ack)
                ack_received += 1

            acked = True
        except socket.timeout:
            print(f"[CLIENT] Timeout attesa ACK per messaggio {i} (tentativo {attempts}), ritrasmetto...")
            time.sleep(RETRY_INTERVAL)

print(f"\n[CLIENT] Totale ACK ricevuti: {ack_received} su {NUM_MESSAGES}")

sock.close()
