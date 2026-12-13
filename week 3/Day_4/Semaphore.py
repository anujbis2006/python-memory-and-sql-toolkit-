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



# asyncio.Semaphore(10)

# Output:
# Starting product 1
# Starting product 2
# Starting product 3
# Starting product 4
# Starting product 5
# Starting product 6
# Starting product 7
# Starting product 8
# Starting product 9
# Starting product 10
# Finished product 1
# Finished product 2
# Finished product 3
# Finished product 4
# Finished product 5
# Finished product 6
# Finished product 7
# Finished product 8
# Finished product 9
# Finished product 10
# Starting product 11
# Starting product 12
# Starting product 13
# Starting product 14
# Starting product 15
# Starting product 16
# Starting product 17
# Starting product 18
# Starting product 19
# Starting product 20
# Finished product 11
# Finished product 12
# Finished product 13
# Finished product 14
# Finished product 15
# Finished product 16
# Finished product 17
# Finished product 18
# Finished product 19
# Finished product 20
# Starting product 21
# Starting product 22
# Starting product 23
# Starting product 24
# Starting product 25
# Starting product 26
# Starting product 27
# Starting product 28
# Starting product 29
# Starting product 30
# Finished product 21
# Finished product 22
# Finished product 23
# Finished product 24
# Finished product 25
# Finished product 26
# Finished product 27
# Finished product 28
# Finished product 29
# Finished product 30
# Starting product 31
# Starting product 32
# Starting product 33
# Starting product 34
# Starting product 35
# Starting product 36
# Starting product 37
# Starting product 38
# Starting product 39
# Starting product 40
# Finished product 31
# Finished product 32
# Finished product 33
# Finished product 34
# Finished product 35
# Finished product 36
# Finished product 37
# Finished product 38
# Finished product 39
# Finished product 40
# Starting product 41
# Starting product 42
# Starting product 43
# Starting product 44
# Starting product 45
# Starting product 46
# Starting product 47
# Starting product 48
# Starting product 49
# Starting product 50
# Finished product 41
# Finished product 42
# Finished product 43
# Finished product 44
# Finished product 45
# Finished product 46
# Finished product 47
# Finished product 48
# Finished product 49
# Finished product 50
# Starting product 51
# Starting product 52
# Starting product 53
# Starting product 54
# Starting product 55
# Starting product 56
# Starting product 57
# Starting product 58
# Starting product 59
# Starting product 60
# Finished product 51
# Finished product 52
# Finished product 53
# Finished product 54
# Finished product 55
# Finished product 56
# Finished product 57
# Finished product 58
# Finished product 59
# Finished product 60
# Starting product 61
# Starting product 62
# Starting product 63
# Starting product 64
# Starting product 65
# Starting product 66
# Starting product 67
# Starting product 68
# Starting product 69
# Starting product 70
# Finished product 61
# Finished product 62
# Finished product 63
# Finished product 64
# Finished product 65
# Finished product 66
# Finished product 67
# Finished product 68
# Finished product 69
# Finished product 70
# Starting product 71
# Starting product 72
# Starting product 73
# Starting product 74
# Starting product 75
# Starting product 76
# Starting product 77
# Starting product 78
# Starting product 79
# Starting product 80
# Finished product 71
# Finished product 72
# Finished product 73
# Finished product 74
# Finished product 75
# Finished product 76
# Finished product 77
# Finished product 78
# Finished product 79
# Finished product 80
# Starting product 81
# Starting product 82
# Starting product 83
# Starting product 84
# Starting product 85
# Starting product 86
# Starting product 87
# Starting product 88
# Starting product 89
# Starting product 90
# Finished product 81
# Finished product 82
# Finished product 83
# Finished product 84
# Finished product 85
# Finished product 86
# Finished product 87
# Finished product 88
# Finished product 89
# Finished product 90
# Starting product 91
# Starting product 92
# Starting product 93
# Starting product 94
# Starting product 95
# Starting product 96
# Starting product 97
# Starting product 98
# Starting product 99
# Starting product 100
# Finished product 91
# Finished product 92
# Finished product 93
# Finished product 94
# Finished product 95
# Finished product 96
# Finished product 97
# Finished product 98
# Finished product 99
# Finished product 100
# Total completed: 100


# Semaphore vs Queue — Difference
# Queue	Semaphore
# Items store karti hai	 | Access limit karta hai
# Producer/consumer pattern	|. Concurrent execution control
# Pending work manage	|. Active work limit
# put() / get()	 |.  acquire() / release()

# Ek line mein:
# - Queue batati hai: kaunsa kaam pending hai?
# - Semaphore batata hai: kitne kaam ek saath chal sakte hain?
# Real backend mein dono ek saath bhi use ho sakte hain.