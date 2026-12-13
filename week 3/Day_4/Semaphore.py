# Ab ek interesting real-world problem.=
# Maan le teri e-commerce website par 100 users ek saath products download kar rahe hain.
# Tera backend ek external API use karta hai.
# Lekin external API ki limit hai ki ek waqt mein maximum 10 requests hi handle kar sakti hai.
# Ab tu kya karega?
# Agar 100 requests ek saath bhej di, toh:
# - API rate limit hit ho sakti hai.
# - Requests fail ho sakti hain.
# - Server par unnecessary load aa sakta hai.
# Yahan use hota hai asyncio.Semaphore.

# Asyncio Semaphore - Ek time par kitne tasks kisi resource ko access kar sakte hain, uski limit control karta hai.
# Restaurant analogy
# Imagine ek restaurant mein 10 tables hain.

# 100 customers aa gaye.
# Lekin ek time par sirf 10 customers baith sakte hain.
# Baaki customers wait karenge.
# Jab ek table free hogi, next customer ko entry milegi.
# Semaphore exactly isi tarah limited access control karta hai.