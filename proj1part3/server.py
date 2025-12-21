# HTTP SERVER IMPLEMENTATION

# importing necessary libraries FOR SOCKET PROGRAMMING
from socket import socket, AF_INET, SOCK_STREAM

# importing os MODULE (USED FOR FILE HANDLING IF NEEDED)
import os

# importing hashlib MODULE FOR PASSWORD HASHING
import hashlib

# importing uuid MODULE FOR SESSION MANAGEMENT (UNIQUE SESSION IDs)
import uuid

# Dictionary TO STORE ACTIVE SESSIONS (session_id : username)
sessions = {}

# Defining host AND PORT NUMBER
# using 0.0.0.0 TO ALLOW EXTERNAL CONNECTIONS
host = '0.0.0.0'
port = 8099

# Creating TCP SOCKET USING IPv4 AND TCP
mySockect = socket(AF_INET, SOCK_STREAM)

# Binding SOCKET TO HOST AND PORT
mySockect.bind((host, port))

# Listening FOR INCOMING CONNECTIONS (MAX 1 CONNECTION IN QUEUE)
mySockect.listen(1)

print("Server is listening on port", port)

# Infinite loop TO KEEP SERVER RUNNING AND ACCEPT MULTIPLE CLIENTS
while True:

    # Accepting a connection FROM CLIENT
    conn, addr = mySockect.accept()

    # Receiving HTTP REQUEST FROM CLIENT
    request = conn.recv(2048).decode()

    # Printing RAW HTTP REQUEST TO TERMINAL (FOR DEBUGGING AND REQUIREMENT)
    print("HTTP Request from", addr, "is :")
    print(request)
    print("  ")
    print("  ")


    # Parsing THE REQUEST LINE (FIRST LINE OF HTTP REQUEST)
    request_line = request.split("\r\n")[0]

    # Extracting THE REQUESTED PAGE FROM REQUEST LINE
    page_requested = request_line.split(" ")[1].strip("/")

    # Handling MAIN ENGLISH PAGE REQUESTS
    if page_requested == "" or page_requested == "main_en.html" or page_requested == "index.html" or page_requested == "en":

        filename = "main_en.html"

        # Opening AND READING HTML FILE
        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()

        # Sending HTML FILE WITH TEXT/HTML CONTENT-TYPE
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    # Handling ARABIC MAIN PAGE REQUESTS
    elif page_requested == "main_ar.html" or page_requested == "ar":

        filename = "main_ar.html"

        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()

        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    # Handling LOGIN PAGE REQUEST (GET METHOD)
    elif (page_requested == "login.html" or page_requested == "login") and "GET" in request_line:

        filename = "login.html"

        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()

        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    # Handling REGISTER PAGE REQUEST (GET METHOD)
    elif (page_requested == "register.html" or page_requested == "register") and "GET" in request_line:

        filename = "register.html"

        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()

        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    elif ".css" in page_requested:
        # Use the requested filename but sanitize it to avoid path traversal
        filename = os.path.basename(page_requested).lstrip("/")
        if not filename:
            filename = "style.css"
        if not os.path.exists(filename):
            filename = "style.css"
        try:
            with open(filename, "r", encoding="utf-8") as f:
                css = f.read()
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/css; charset=utf-8\r\n\r\n"
                + css
            )
        except FileNotFoundError:
            response = "HTTP/1.1 404 Not Found\r\nContent-Type: text/plain; charset=utf-8\r\n\r\nCSS file not found."
        conn.sendall(response.encode())

    # Handling JPG IMAGE REQUEST
    elif page_requested.endswith(".jpg"):

        filename = "images/Tawba.jpg"

        # Opening IMAGE FILE IN BINARY MODE
        try:
            with open(filename, "rb") as f:
                file = f.read()
            # Sending IMAGE FILE WITH IMAGE/JPG CONTENT-TYPE
            response = "HTTP/1.1 200 OK\r\nContent-Type: image/jpg\r\n\r\n"
            conn.sendall(response.encode() + file)
        except FileNotFoundError:
            response = "HTTP/1.1 404 Not Found\r\nContent-Type: text/plain; charset=utf-8\r\n\r\nImage not found."
            conn.sendall(response.encode())

    # Handling PNG IMAGE REQUEST
    elif page_requested.endswith(".png"):

        filename = "images/ibrahim.png"

        with open(filename, "rb") as f:
            file = f.read()

        response = "HTTP/1.1 200 OK\r\nContent-Type: image/png\r\n\r\n"
        conn.sendall(response.encode() + file)

    # Handling JPEG IMAGE REQUEST
    elif page_requested.endswith(".jpeg"):

        filename = "images/Kinda.jpeg"

        with open(filename, "rb") as f:
            file = f.read()

        response = "HTTP/1.1 200 OK\r\nContent-Type: image/jpeg\r\n\r\n"
        conn.sendall(response.encode() + file)

    # Handling REDIRECTION TO CHATGPT WEBSITE USING 307 STATUS CODE
    elif page_requested == "chat":

        linkChatGPT = "https://chat.openai.com/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkChatGPT}\r\n\r\n"
        conn.sendall(response.encode())

    # Handling REDIRECTION TO CLOUDFLARE WEBSITE
    elif page_requested == "cf":

        linkCF = "https://www.cloudflare.com/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkCF}\r\n\r\n"
        conn.sendall(response.encode())

    # Handling REDIRECTION TO RITAJ WEBSITE
    elif page_requested == "rt":

        linkRitaj = "https://ritaj.birzeit.edu/"
        response = f"HTTP/1.1 307 Found\r\nLocation: {linkRitaj}\r\n\r\n"
        conn.sendall(response.encode())

    # Handling REGISTER FORM SUBMISSION (POST METHOD)
    elif page_requested == "register" and "POST" in request_line:

        # Splitting REQUEST INTO HEADERS AND BODY
        headers, body = request.split("\r\n\r\n", 1)

        # Extracting USERNAME AND PASSWORD FROM REQUEST BODY
        username = body.split("&")[0].split("=")[1]
        password = body.split("&")[1].split("=")[1]

        # Hashing PASSWORD USING SHA-256
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        # Storing USER CREDENTIALS IN FILE
        with open("users.txt", "a") as f:
            f.write(f"{username}:{hashed_password}\n")

        # Serve a dedicated registration success page and inject the username
        try:
            with open("register_success.html", "r", encoding="utf-8") as f:
                page = f.read()
            page = page.replace("{{username}}", username)
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + page
            conn.sendall(response.encode())
        except FileNotFoundError:
            response_body = "<html><body><h1>Registration Successful</h1></body></html>"
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + response_body
            conn.sendall(response.encode())

    # Handling LOGIN FORM SUBMISSION (POST METHOD)
    elif page_requested == "login" and "POST" in request_line:

        headers, body = request.split("\r\n\r\n", 1)

        username = body.split("&")[0].split("=")[1]
        password = body.split("&")[1].split("=")[1]

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        # Flag TO CHECK IF USER CREDENTIALS ARE VALID
        credentials_valid = False

        # Reading USERS FILE
        with open("users.txt", "r") as f:
            users = f.readlines()

        # Validating USERNAME AND PASSWORD
        for user in users:
            stored_username, stored_hashed_password = user.strip().split(":")
            if stored_username == username and stored_hashed_password == hashed_password:
                credentials_valid = True
                break

        # If LOGIN IS SUCCESSFUL
        if credentials_valid:

            # Generating UNIQUE SESSION ID
            session_id = str(uuid.uuid4())
            sessions[session_id] = username

            # Set cookie and redirect to the protected page so the URL changes
            response = (
                "HTTP/1.1 302 Found\r\n"
                f"Set-Cookie: session_id={session_id}; HttpOnly\r\n"
                "Location: /protected.html\r\n\r\n"
            )
        else:
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html; charset=utf-8\r\n\r\n"
                "<h1>Login Failed</h1>"
            )

        conn.sendall(response.encode())
        continue

    # Handling ACCESS TO PROTECTED PAGE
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
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + page
                conn.sendall(response.encode())
            else:
                try:
                    with open("unauthorized.html", "r", encoding="utf-8") as f:
                        page = f.read()
                    response = "HTTP/1.1 401 Unauthorized\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + page
                    conn.sendall(response.encode())
                except FileNotFoundError:
                    conn.sendall(b"HTTP/1.1 401 Unauthorized\r\n\r\n")
        else:
            try:
                with open("unauthorized.html", "r", encoding="utf-8") as f:
                    page = f.read()
                response = "HTTP/1.1 401 Unauthorized\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + page
                conn.sendall(response.encode())
            except FileNotFoundError:
                conn.sendall(b"HTTP/1.1 401 Unauthorized\r\n\r\n")

    # Handling LOGOUT REQUEST AND REMOVING SESSION
    elif page_requested == "logout":


        cookie = ""

        for line in request.split("\r\n"):
            if line.startswith("Cookie:"):
                cookie = line

        if "session_id=" in cookie:
            session_id = cookie.split("session_id=")[1]
            sessions.pop(session_id, None)

        # Delete cookie and redirect to home
        response = (
            "HTTP/1.1 302 Found\r\n"
            "Set-Cookie: session_id=deleted; Max-Age=0; HttpOnly\r\n"
            "Location: /main_en.html\r\n\r\n"
        )
        conn.sendall(response.encode())

    # Handling PAGE NOT FOUND (404 ERROR)
    else:

        filename = "fileNotFound.html"

        with open(filename, "r", encoding="utf-8") as f:
            file = f.read()

        response = "HTTP/1.1 404 Not Found\r\nContent-Type: text/html; charset=utf-8\r\n\r\n" + file
        conn.sendall(response.encode())

    # Closing CLIENT CONNECTION
    conn.close()
