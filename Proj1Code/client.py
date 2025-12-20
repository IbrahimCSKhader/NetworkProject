#importing socket module CREATE TCP AND UDP CLIENT
from socket import socket, AF_INET, SOCK_DGRAM ,SOCK_STREAM
# setting server address AND PORTS wich server is listening on 8090 AND 8091 for TCP AND UDP RESPECTIVELY
serverName = 'localhost'
serverTCPPort = 8090 
serverUDPPort=8091
print("Start client ")
# defining messages TO BE SENT USING TCP START AND END
message1 ="START"
message2 ="END"


# TCP client socket
TCPClientSocket = socket(AF_INET, SOCK_STREAM)
TCPClientSocket.connect((serverName, serverTCPPort))
#  UDP client socket
UDPclientSocket = socket(AF_INET, SOCK_DGRAM)
# SEND FIRST MESSAGE USING TCP



# SEND the numbers from 0 to 1000000 USING UDP
numbers=1000000

my_msg = f"{message1}|{numbers}"
TCPClientSocket.send(my_msg.encode())
for i in range (numbers):
    UDPclientSocket.sendto(str(i).encode(), (serverName, serverUDPPort))
# SET TIMEOUT FOR UDP SOCKET
# this part will slolve the problem of packet loss in UDP by resending the FINISH message until we get an ACK from the server
UDPclientSocket.settimeout(1)  
# this loop will keep sending FINISH message until we receive FINISH_ACK from the server
while True:
    UDPclientSocket.sendto("FINISH".encode(), (serverName, serverUDPPort))
    print("Sent: FINISH")

    try:
        msg, _ = UDPclientSocket.recvfrom(1024)
        if msg.decode() == "FINISH_ACK":
            print("Received FINISH_ACK")
            break  
    except:
        print("No ACK... Resending FINISH")

# SEND LAST MESSAGE USING TCP
TCPClientSocket.send(message2.encode())
# CLOSE THE SOCKETS
TCPClientSocket.close()
UDPclientSocket.close()


