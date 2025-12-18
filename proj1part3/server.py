# HTTP SERVER IMPLEMENTATION

#importing necessary libraries
from socket import socket, AF_INET, SOCK_STREAM
import os 
import hashlib
# importing uuid FOR SESSION MANAGEMENT
import uuid
# Dictionary TO STORE SESSIONS
sessions = {}
# Defining host and port
host = 'localhost'
port = 8099
mySockect = socket(AF_INET, SOCK_STREAM)
mySockect.bind((host, port))
# Listening for incoming connections
mySockect.listen(1)
print("Server is listening on port", port)
# Infinite loop FOR CONNECTIONS
while True:
    # Accepting a connection FROM CLIENT AND RECEIVING REQUEST
    conn, addr = mySockect.accept()
    request = conn.recv(2048).decode()

    if not request:
        conn.close()
        continue

    # Parsing the request line
    request_line = request.split("\r\n")[0]
    # Extracting the requested page BY SPLITTING THE REQUEST LINE
    page_requested = request_line.split(" ")[1].strip("/")

    # print("Request from client:", request_line)
    # Handling different requested pages LIKE HTML, CSS, IMAGES, AND REDIRECTIONS
    if page_requested == "" or page_requested == "main_en.html" or page_requested == "index.html" or page_requested == "en":
        filename = "main_en.html"
        # Opening AND READING THE FILE
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        # Creating THE HTTP RESPONSE WICH INCLUDES STATUS LINE, HEADERS, AND BODY
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        # SENDING THE RESPONSE BACK TO THE CLIENT
        conn.sendall(response.encode())

    elif page_requested == "main_ar.html" or page_requested == "ar":
        filename = "main_ar.html"
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    elif (page_requested == "login.html" or page_requested == "login") and "GET" in request_line:
        filename = "login.html"
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    elif (page_requested == "register.html" or page_requested == "register") and "GET" in request_line:
        filename = "register.html"
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    elif page_requested.__contains__(".css"):
        filename = "style.css"
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/css; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    elif page_requested.__contains__(".jpg"):
        filename = "test2.jpg"
        with open(filename, "rb") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: image/jpg\r\n\r\n"
        conn.sendall(response.encode() + file)

    elif page_requested.__contains__(".png"):
        filename = "test.png"
        with open(filename, "rb") as f:
            file = f.read()
        response = "HTTP/1.1 200 OK\r\nContent-Type: image/png\r\n\r\n"
        conn.sendall(response.encode() + file)

    elif page_requested == "chat":
        linkChatGPT = "https://chat.openai.com/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkChatGPT}\r\n\r\n"
        conn.sendall(response.encode())

    elif page_requested == "cf":
        linkCF = "https://www.cloudflare.com/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkCF}\r\n\r\n"
        conn.sendall(response.encode())

    elif page_requested == "rt":
        linkRitaj = "https://ritaj.birzeit.edu/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkRitaj}\r\n\r\n"
        conn.sendall(response.encode())

    elif page_requested == "register" and "POST" in request_line:
        headers, body = request.split("\r\n\r\n", 1)
        username = body.split("&")[0].split("=")[1]
        password = body.split("&")[1].split("=")[1]
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        with open("users.txt", "a") as f:
            f.write(f"{username}:{hashed_password}\n")
        response_body = "<html><body><h1>Registration Successful</h1></body></html>"
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + response_body
        conn.sendall(response.encode())

    elif page_requested == "login" and "POST" in request_line:
        headers, body = request.split("\r\n\r\n", 1)
        username = body.split("&")[0].split("=")[1]
        password = body.split("&")[1].split("=")[1]
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        credentials_valid = False
        with open("users.txt", "r") as f:
            users = f.readlines()
        for user in users:
            stored_username, stored_hashed_password = user.strip().split(":")
            if stored_username == username and stored_hashed_password == hashed_password:
                credentials_valid = True
                break

        if credentials_valid:
            session_id = str(uuid.uuid4())
            sessions[session_id] = username
            with open("protected.html", "r", encoding="utf-8") as f:
                page = f.read()
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html; charset=utf-8\r\n"
                f"Set-Cookie: session_id={session_id}; HttpOnly\r\n\r\n"
                + page
            )
        else:
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html; charset=utf-8\r\n\r\n"
                "<h1>Login Failed</h1>"
            )
        conn.sendall(response.encode())

    elif page_requested == "protected.html":
        cookie = ""
        for line in request.split("\r\n"):
            if line.startswith("Cookie:"):
                cookie = line

        if "session_id=" in cookie:
            session_id = cookie.split("session_id=")[1]
            if session_id in sessions:
                with open("protected.html", "r", encoding="utf-8") as f:
                    page = f.read()
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + page
                conn.sendall(response.encode())
            else:
                conn.sendall(b"HTTP/1.1 401 Unauthorized\r\n\r\n")
        else:
            conn.sendall(b"HTTP/1.1 401 Unauthorized\r\n\r\n")

    elif page_requested == "logout":
        cookie = ""
        for line in request.split("\r\n"):
            if line.startswith("Cookie:"):
                cookie = line

        if "session_id=" in cookie:
            session_id = cookie.split("session_id=")[1]
            sessions.pop(session_id, None)

        response = (
            "HTTP/1.1 200 OK\r\n"
            "Set-Cookie: session_id=deleted; Max-Age=0\r\n\r\n"
            "<h1>Logged out</h1>"
        )
        conn.sendall(response.encode())

    else:
        filename = "fileNotFound.html"
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()
        response = "HTTP/1.1 404 Not Found\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    conn.close()
