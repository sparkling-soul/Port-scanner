import socket
from queue import Queue
import threading

target='192.168.56.1'
queue= Queue()
open_port=[]

def portscan(port):
    try:
        soc= socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        soc.connect((target,port))
        return True
    except:
        return False

def fillqueue(port_list):
    for port in port_list:
        queue.put(port)

def worker():
    while not queue.empty():
        port=queue.get()
        portscan(port)
        if portscan(port):
            print('open {} port found '.format(port))
            open_port.append(port)
port_list=range(1,1000)
fillqueue(port_list)

thred_list=[]
for i in range(100):
    thred= threading.Thread(target=worker)
    thred_list.append(thred)

for thred in thred_list:
    thred.start()
for i in thred_list:
    thred.join()
print('open ports are',open_port)