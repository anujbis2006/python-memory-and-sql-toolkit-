# Ab ek important engineering concept.

# Multiprocessing hamesha faster nahi hota.

# Actually, small tasks ke liye multiprocessing normal execution se slower bhi ho sakta hai.
# 1. Kyun?
# Jab tu process create karta hai toh operating system ko extra work karna padta hai.

# For example:
# 1. New process create karna.
# 2. Python interpreter initialize karna.
# 3. Memory allocate karna.
# 4. Arguments transfer karna.
# 5. Result collect karna.
# 6. Process cleanup karna.
# In sab mein time lagta hai.

# Isko hum Process Creation Overhead kehte hain.
# 2. Example samajh
# Maan le tujhe 10 numbers ka square calculate karna hai.

# Normal execution:
# for n in numbers:    square(n)



# Multiprocessing:
# - 4 workers create kar.
# - Tasks distribute kar.
# - Results collect kar.
# - Workers close kar.
# Ab soch, agar calculation sirf microseconds mein complete ho rahi hai toh process creation mein hi zyada time lag sakta hai.
# 3. Context Switching
# Operating System jab CPU ko ek running process se doosre process par switch karta hai, usko context switching kehte hain.

# Example:
# Process A → Process B → Process C → Process A


# OS ko current process ki execution state save karke next process ki state restore karni padti hai.

# Iska bhi overhead hota hai.
# 4. Too many processes kyun nahi banane chahiye?
# Maan le tere laptop mein 8 logical CPU cores hain.

# Aur tu 500 CPU-heavy processes create kar deta hai.

# Iska matlab ye nahi ki tere paas 500 cores aa gaye.

# Processes CPU time ke liye compete karenge.

# Consequences:
# - More context switching.
# - More memory consumption.
# - More scheduling overhead.
# - Performance degradation.
# Isliye workers ki count carefully choose karni chahiye