import socket
import re
from urllib import response

HOST = '127.0.0.1'
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1) # to cislo =  pocet klientu, ktere se mohou pripojit, nez se dalsi odmita
    conn, addr = s.accept()
    with conn:
        print('Connected by', addr)
        while True:
            data = conn.recv(4096)
            if not data: break
            (headers, body) = data.split(b"\r\n\r\n", 1)
            splitheaders = headers.split(b"\r\n")
            class Request:
                def __init__(self,headers,body):
                    self.headers = headers
                    self.body = body
                    self.method = None
                    self.path = None
                    self.version = None
                def parse(self):
                    req = {}
                    for (index, item) in enumerate(splitheaders):
                        key = b"".join(re.findall(b"^[A-Za-z0-9-]+(?=:)|^[A-Z]+(?= /)", item)).decode()
                        if index == 0:
                            value = item.decode().split(" ")
                            self.method = value[0]
                            self.path = value[1]
                            self.version = value[2]
                        else:
                            value = item.decode().split(" ", 1)
                            req[key] = value[1]
                    self.headers = req;
            class Response:
                def __init__(self,request):
                    self.request = request
                    self.response_body = "Sebevrazda!"
                    self.response = (
                        f"{self.request.version} 200 OK\r\n"
                        "Content-Type: text/html; charset=utf-8\r\n"
                        f"Content-Length: {len(self.response_body.encode('utf-8'))}\r\n"
                        "Connection: close\r\n"
                        "\r\n"
                        f"{self.response_body}"
                    )
            request = Request(splitheaders,body.decode())
            request.parse()
            response = Response(request)
            conn.sendall(response.response.encode("utf-8"))
            