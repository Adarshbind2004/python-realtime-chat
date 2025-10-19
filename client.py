import socket
import threading

"""
Simple chat client
"""

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if message:
                print(f"
{message}")
        except:
            print("Connection closed")
            sock.close()
            break


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', 5555))

    thread = threading.Thread(target=receive_messages, args=(sock,))
    thread.daemon = True
    thread.start()

    while True:
        msg = input("")
        if msg.lower() == 'quit':
            break
        sock.send(msg.encode('utf-8'))

    sock.close()

if __name__ == '__main__':
    main()
