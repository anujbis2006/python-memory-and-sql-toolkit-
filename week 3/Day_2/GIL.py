# # # GIL — Global Interpreter Lock
# # Ye multiprocessing samajhne ka sabse important reason hai.
# # 1. GIL hota kya hai?
# # GIL ka full form hai Global Interpreter Lock.

# # Conventional CPython mein GIL ek lock hai jo ek time par ek thread ko Python bytecode execute karne deta hai within a given interpreter.

# # Simple language mein:

# # Maan le tere paas 4 threads hain.

# # Aur sab CPU-intensive calculations kar rahe hain.

# # Normally tu expect karega ki 4 threads simultaneously CPU calculations karenge.

# # Lekin conventional GIL-enabled CPython mein ek interpreter ke andar ek time par generally ek hi thread Python bytecode execute kar sakta hai.
def calculate():
    total = 0

    for i in range(10_000_000):
        total += i

    return total

# Is function ka kaam 1 se lekar 9,999,999 tak numbers add karna hai.

# Ab isko threads aur processes se run karne ka difference baad mein benchmark karenge.

# Ek important distinction:
# - CPU-bound tasks: Multiprocessing often helps.
# - I/O-bound tasks: Multithreading often helps.
# Ek technical exception: Modern Python mein free-threaded CPython builds bhi available hain, jahan GIL disable kiya ja sakta hai. Lekin hum abhi conventional CPython ke behaviour ko study kar rahe hain.