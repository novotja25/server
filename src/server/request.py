import re
class Req:
    def __init__(self, payload: bytes):
        [head, body] = payload.split(b"\r\n\r\n", 1)
        h = head.decode().split("\r\n")
        header_list = h[1:]
        (self.method, self.uri, self.version) = h[0].split(" ")
        self.body = body
        self.headers = {}
        for header in header_list:
            (name, val) = header.split(":", 1)
            self.headers[name.strip()] = val.strip()