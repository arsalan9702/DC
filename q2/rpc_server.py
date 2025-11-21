from xmlrpc.server import SimpleXMLRPCServer
# from xmlrpc.server import ThreadingXMLRPCServer
from socketserver import ThreadingMixIn

class ThreadingXMLRPCServer(ThreadingMixIn, SimpleXMLRPCServer):
    pass

def add(a, b):
    print(f"Executing add({a}, {b})")
    return a+b

def sort_list(arr):
    print(f"Sorting list: {arr}")
    return sorted(arr)

server = ThreadingXMLRPCServer(('localhost', 8000), allow_none=True)
print("Listening on port 8000...")

server.register_function(add, 'add')
server.register_function(sort_list, 'sort_list')

server.serve_forever()

