# Computer Networking & TCP Socket Programming
# 1. Sabse pehle samajh: Networking hoti kya hai?
# Imagine kar:
# - Tu apne MacBook par Instagram open karta hai.
# - Tu kisi ki profile search karta hai.
# - Instagram ka server tere laptop par nahi hai.
# - Tera laptop internet ke through Instagram ke server ko request bhejta hai.
# - Server response bhejta hai.
# - Tere screen par profile show ho jaati hai.
# Ye communication hi networking hai.








# hyperskill.org


# Real backend connection:

# Jab tu FastAPI mein API banayega, tab bhi exactly yahi process hoga:

# Frontend → HTTP Request → Backend Server → Database → Response

# Lekin iske neeche networking ka mechanism kaam karta hai.
# 2. Client aur Server kya hote hain?
# CLIENT

# Request bhejta hai

# Network communication

# SERVER

# Request process karke response deta hai


# Example:
# Client	Server
# Browser	Instagram
# Mobile app	Backend API
# Python script	TCP server
# Frontend	FastAPI

# Yaad rakh: Client aur server koi specific machine nahi hain. Ye communication mein unke roles hain.
# 3. IP Address kya hota hai?
# Imagine kar ki tujhe kisi friend ke ghar jaana hai.

# Uske ghar ka address chahiye.

# Similarly, internet par kisi device ko identify karne ke liye IP address use hota hai.

# Example:
# 192.168.1.10



# Do important types:
# - IPv4: 192.168.1.10
# - IPv6: 2001:db8::1
# Ek special IP:
# 127.0.0.1



# Isko localhost kehte hain.

# Matlab apna hi computer.

# Backend development mein jab tu local FastAPI server run karta hai:
# uvicorn main:app --reload


# Toh generally tu isko yahan access karta hai:
# http://127.0.0.1:8000



# 4. Port Number kya hota hai?
# Ab ek interesting analogy.

# IP address = Building ka address.

# Port number = Building ke andar particular room ka number.

# Ek computer par multiple applications simultaneously chal sakti hain. Unki communication identify karne ke liye ports use hote hain.

# Examples:
# Port	Common use
# 80	HTTP
# 443	HTTPS
# 5432	PostgreSQL (default)
# 6379	Redis (default)
# 8000	Common FastAPI development port
# 22	SSH

# Example:
# 127.0.0.1:8000


# - 127.0.0.1 = IP address
# - 8000 = Port number
# Matlab: Apne computer ke port 8000 par running application se connect karo.
# 5. TCP vs UDP – Bahut important
# Ye dono transport layer protocols hain.

# Imagine tu kisi ko parcel bhej raha hai.

# TCP (Transmission Control Protocol)

# TCP ensure karta hai ki data reliably communicate ho.
# - Connection establish hota hai.
# - Data ordered way mein receive hota hai.
# - Lost data ko retransmit kiya ja sakta hai.
# - Delivery aur error checking mechanisms hote hain.
# Example:
# - Banking applications
# - Web applications
# - File transfers
# - PostgreSQL connections
# UDP (User Datagram Protocol)

# UDP mein connection establish karne ka TCP jaisa handshake nahi hota.
# - Low overhead.
# - Delivery guarantee nahi.
# - Ordering guarantee nahi.
# - Fast communication ke liye useful.
# Example:
# - Live streaming
# - Online gaming
# - DNS queries
# - Real-time communication
# TCP vs UDP
# TCP
# Reliable delivery

# Order, retransmission and connection management.

# UDP
# Low overhead

# No delivery or ordering guarantee.



# Interview question: Why does a banking application generally prefer TCP over UDP?

# Answer: Because reliable and ordered data delivery is important for banking transactions. UDP does not guarantee delivery or ordering.
# 6. TCP Three-Way Handshake
# Ab TCP ka ek important concept.

# Jab client aur server TCP connection establish karte hain, toh generally three-way handshake hota hai.








# blog.jargoniseasy.com


# Three steps:
# 1. SYN: Client server ko bolta hai: Connection establish karna hai.
# 2. SYN-ACK: Server bolta hai: Request mil gayi, main ready hoon.
# 3. ACK: Client confirm karta hai: Great, connection establish.
# Ab dono communicate kar sakte hain.

# Yaad rakh:
# Client             Server
#   |                   |
#   |------ SYN ------->|
#   |                   |
#   |<---- SYN-ACK -----|
#   |                   |
#   |------ ACK ------->|
#   |                   |
#   |   CONNECTED       |


# 7. Ab actual Python Socket Programming!
# Ab tak concepts samjhe. Lekin actual backend engineer banne ke liye code likhna zaroori hai.

# Python mein socket module networking communication provide karta hai.