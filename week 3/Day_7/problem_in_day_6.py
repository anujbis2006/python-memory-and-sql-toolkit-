# Sabse pehle: Day 6 wale server mein kya problem thi?
# Yaad kar apna code:
# while True:    conn, addr = server.accept()    thread = threading.Thread(        target=handle_client,        args=(conn, addr)    )    thread.start()


# Ye kaam karta hai. Lekin imagine kar:
# - 10 clients connected.
# - 100 clients connected.
# - 10,000 clients connected.
# Har connection ke liye ek naya thread create ho raha hai.

# Problem:
# - Memory usage badhegi.
# - Thread management expensive hoga.
# - Context switching overhead badhega.
# - Server par excessive connections load daal sakte hain.
# Real backend engineers ka kaam sirf functionality banana nahi, balki resources ko efficiently manage karna bhi hai.

# Aaj hum ye problems solve karenge.
# 2. Socket Timeout kya hota hai?
# Imagine tu kisi friend ko phone karta hai.

# Friend phone nahi uthata. Tu indefinitely wait nahi karega, right?

# Networking mein bhi same problem hai.