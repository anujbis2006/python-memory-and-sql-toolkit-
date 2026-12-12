# Future -  ek object ha jo represnt karta h ki koi operation 
# future mein result prodiuce karega 

# Lifecycle of Future object:
# 1. Pending: Future object create hota hai, lekin abhi tak result
#    available nahi hai.
# 2. Running: Future object ke associated operation execute ho raha hai.
# 3. Done: Future object ka operation complete ho gaya hai, aur result
#    available hai. Result ya toh successful ho sakta hai ya exception
#    raise ho sakta hai.

# different between Future and Task:
# future - ek object ha jo represent karta h ki koi operation future mein result produce karega.
# task - ek special type ka future object ha jo represent karta h ki koi coroutine future mein
