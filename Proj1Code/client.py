from socket import socket, AF_INET, SOCK_DGRAM ,SOCK_STREAM
serverName = 'localhost'
serverTCPPort = 8090 
serverUDPPort=8091
print("hello i am client")
message1 ="START"
message2 ="END"


# TCP client socket
TCPClientSocket = socket(AF_INET, SOCK_STREAM)
TCPClientSocket.connect((serverName, serverTCPPort))
#  UDP client socket
UDPclientSocket = socket(AF_INET, SOCK_DGRAM)
# SEND FIRST MESSAGE USING TCP


# bad code
# TCPClientSocket.send(message1.encode())

# SEND the numbers from 0 to 1000000 USING UDP
numbers=1000

my_msg = f"{message1}|{numbers}"
TCPClientSocket.send(my_msg.encode())
for i in range (numbers):
    UDPclientSocket.sendto(str(i).encode(), (serverName, serverUDPPort))

UDPclientSocket.settimeout(1)  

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


