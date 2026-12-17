# Echo server program
import socket
import re
from collections import Counter, defaultdict
from request import Req


HOST = '127.0.0.1'                 # Symbolic name meaning all available interfaces
PORT = 8080                          # Arbitrary non-privileged port
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    conn, addr = s.accept()
    with conn:
        print('Connected by', addr)
        while True:
            data = conn.recv(1024)
            if not data: break
            reqq = Req(data)
            print (reqq.body)
            response = (
                f"{reqq.version} 200 OK\r\n"
                f"Content-Type: {reqq.headers.get('Content-Type', 'text/plain; charset=utf-8')}\r\n"
                f"Content-Length: {len(reqq.body)}\r\n"
                f"Connection: {reqq.headers.get('Connection', 'close')}\r\n"
                "\r\n"
                f"{reqq.body.decode()}"
            )
            print(response)
            conn.sendall(response.encode('utf-8'))
            break