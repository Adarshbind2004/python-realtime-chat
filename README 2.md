# Python Real-Time Chat Application

This is a simple real-time chat application built in Python using sockets and threading.

## Files
- `server.py`: Chat server to accept connections and broadcast messages between clients.
- `client.py`: Chat client to connect to the server, send, and receive messages.

## How to Use

1. Run `server.py` to start the chat server:
```
python server.py
```

2. Run `client.py` to start a chat client:
```
python client.py
```

3. Type messages in the client window and press Enter to send.

4. Type `quit` to exit the client.

## Features

- Multiple clients can connect to the server and chat in real-time.
- Simple and easy to extend.
