#importing socket module CREATE TCP AND UDP SERVER
from socket import socket, AF_INET, SOCK_DGRAM ,SOCK_STREAM
# setting PORTS wich server will listen on 8090 AND 8091 for TCP AND UDP RESPECTIVELY
serverTCPPort=8090
serverUDPPort=8091


# TCP conn 
serverTCPSocket = socket(AF_INET,SOCK_STREAM)
serverTCPSocket.bind(('',serverTCPPort))
serverTCPSocket.listen(1)

# UDP conn
serverUDPSocket = socket(AF_INET, SOCK_DGRAM)
serverUDPSocket.bind(('', serverUDPPort))
print ("The server is ready to receive on port", serverUDPPort)

# ACCEPT CONNECTION FROM TCP CLIENT
connectionSocket, addr = serverTCPSocket.accept()
# RECEIVE THE FIRST MESSAGE CONTAINING "START AND NUMBER OF MESSAGES"
data = connectionSocket.recv(1024).decode()
start, numbers = data.split("|")

print("START MESSAGE =", start)
print("NUMBERS =", numbers)
# RECEIVE THE NUMBERS FROM UDP CLIENT AND COUNT THE OUT OF ORDERED NUMBERS
i=0
# counter for out of order numbers
exordered=0
# variable to store the last received number
lastNumber=-1
# Infinite loop TO RECEIVE MESSAGES
while True:
    # RECEIVE MESSAGE FROM UDP CLIENT
    msg, cadd = serverUDPSocket.recvfrom(2048)
    # DECODE THE MESSAGE
    msg = msg.decode()
    # CHECK IF THE MESSAGE IS "FINISH"
    if msg == "FINISH":
        
        print("Received FINISH")
        # SEND ACKNOWLEDGEMENT BACK TO CLIENT
        serverUDPSocket.sendto("FINISH_ACK".encode(), cadd)
        break
    else:
        # INCREMENT THE COUNTER FOR RECEIVED NUMBERS
        i+=1
        msg=int(msg)
    # CHECK IF THE NUMBER IS OUT OF ORDER
    if msg != lastNumber + 1:
        # INCREMENT THE OUT OF ORDER COUNTER
        exordered += 1
    # UPDATE THE LAST RECEIVED NUMBER
    lastNumber = msg

    print("the number is : " , " .... ", msg)

print("count of unordered numbers is: ",exordered)
print("count of numbers arrived is : ", (i))
# RECEIVE THE LAST MESSAGE "END" FROM TCP CLIENT
end = connectionSocket.recv(1024).decode()
print("last sentance", end)

