# Synchronization kya hota hai?
# Suppose ek bank account mein ₹1,000 balance hai.

# Do threads ek hi time par account access kar rahe hain:
# - Thread A: ₹500 deposit karna chahta hai.
# - Thread B: ₹200 withdraw karna chahta hai.
# Dono same balance ko ek saath read aur update kar sakte hain. Agar proper control nahi hua, toh final balance galat ho sakta hai.

# Synchronization ka matlab hai multiple threads ko coordinate karna, taaki shared resources safely access ho sakein.
# 2. Race Condition
# Important interview topic
# Race Condition tab hoti hai jab multiple threads shared data ko access ya modify karte hain, aur final result execution timing/order par depend karta hai.

# Example:
# balance = 1000


# - Thread A balance read karta hai: 1000.
# - Thread B bhi balance read karta hai: 1000.
# - Thread A ₹500 add karke 1500 save karta hai.
# - Thread B ₹200 subtract karke 800 save karta hai.
# Final balance 800 ho sakta hai, jabki correct balance 1300 hona chahiye.

# Is problem ko Race Condition kehte hain.
# 3. Critical Section
# Critical Section program ka woh part hota hai jahan shared resource ya shared data access/modify hota hai.

# Example:
# balance = balance + 500


# Agar multiple threads is statement ko simultaneously execute karte hain, toh race condition ho sakti hai.

# Isliye critical section ko protect karna zaroori hai.
# 4. Mutex / Lock
# Mutex ka matlab hai Mutual Exclusion.

# Simple language mein: ek time par sirf ek thread ko protected section mein enter karne dena.

# Python mein hum threading.Lock() use karte hain.
# Lock ka concept
# Thread A

# Lock acquired

# Critical Section

# Executing


# Thread B

# Waiting for lock

# Wait

# Until A releases


# Thread A lock release karega, tab Thread B enter kar sakta hai.