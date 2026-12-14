# Problem kya hai?

# Imagine:
# - Client A connect hua.
# - Client B connect hua.
# - Client C connect hua.
# Server accept() se A ko accept karta hai aur phir uske saath communication mein busy ho jata hai.

# Agar A slow hai, toh B aur C ko wait karna pad sakta hai.

# Ye scalability problem hai.
# 2. Threading se problem solve karenge
# Imagine ek restaurant hai.

# Without threading:

# Ek waiter hai jo ek customer ka complete order lene ke baad hi doosre customer ke paas jaata hai.

# With threading:

# Har customer ko alag waiter milta hai. Multiple customers simultaneously serve ho sakte hain.