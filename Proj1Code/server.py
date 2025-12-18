from socket import socket, AF_INET, SOCK_DGRAM ,SOCK_STREAM
from heapq import heappop, heappush
serverTCPPort=8090
serverUDPPort=8091

# heap i will use it to check the order 
max_heap = []

# TCP conn 
serverTCPSocket = socket(AF_INET,SOCK_STREAM)
serverTCPSocket.bind(('',serverTCPPort))
serverTCPSocket.listen(1)


serverUDPSocket = socket(AF_INET, SOCK_DGRAM)
serverUDPSocket.bind(('', serverUDPPort))
print ("The server is ready to receive")

connectionSocket, addr = serverTCPSocket.accept()

data = connectionSocket.recv(1024).decode()
start, numbers = data.split("|")

print("first sentance", start)
print("NUMBERS =", numbers)
i=0
exordered=0
lastNumber=-1
while True:
    msg, cadd = serverUDPSocket.recvfrom(2048)
    msg = msg.decode()

    if msg == "FINISH":
        print("Received FINISH")
        serverUDPSocket.sendto("FINISH_ACK".encode(), cadd)
        break
    else:
        i+=1
        msg=int(msg)
        
    if msg != lastNumber + 1:
        exordered += 1

    lastNumber = msg

    print("the number is : " , " .... ", msg)

print("count of unordered numbers is: ",exordered)
print("count of numbers arrived is : ", (i+1))

end = connectionSocket.recv(1024).decode()
print("last sentance", end)

